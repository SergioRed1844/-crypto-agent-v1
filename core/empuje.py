"""Empuje (17-dic-2026): ¿cuánto más puede subir una acción que ya va en verde?

Indicadores de impulso de hoy (RSI 14 diario y semanal, MACD, promedios de 20/50/200 días, volumen, velas) y qué pasó
después en días parecidos de su propia historia. Día parecido: subida del día >= SUBIDA_MIN, RSI 14 a +-RSI_BANDA del
de hoy y del mismo lado del promedio de 50 días; se toma uno por racha (separación mínima SEPARA días). Por día
parecido guarda el retorno a 5/10/20 días y el máximo y mínimo dentro de 5 y 20 días, para medir cualquier umbral.
El último día (hoy, a medio día si el mercado está abierto) no se cuenta. Datos: yfinance (ajustados).
Flujo de dinero: CMF de 20 días, OBV de 20 días contra el volumen y volumen de días que suben contra días que bajan.
Variables: EMPUJE_SUBIDA (subida mínima del día, 0.03) y EMPUJE_RET20 (banda del retorno de 20 días; 0 = sin filtro).
Uso: python -m core.empuje OUT_DIR TICKER [TICKER...]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

import os

SUBIDA_MIN = float(os.environ.get("EMPUJE_SUBIDA", "0.03"))
RET20_BANDA = float(os.environ.get("EMPUJE_RET20", "0")) or None  # si se da, el retorno de 20 días debe quedar a +-banda del de hoy
RSI_BANDA = 8.0
SEPARA = 5
HORIZ = (5, 10, 20)
DISTANCIAS = (0.005, 0.01, 0.015, 0.02, 0.025, 0.03)  # lo que falta para la línea de venta (regla de venta anticipada)


def rsi(c: pd.Series, n: int = 14) -> pd.Series:
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    out = 100 - 100 / (1 + up / dn.replace(0, np.nan))
    return out.mask((dn == 0) & (up > 0), 100.0)


def macd(c: pd.Series) -> tuple[pd.Series, pd.Series, pd.Series]:
    m = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    s = m.ewm(span=9, adjust=False).mean()
    return m, s, m - s


def parecidos(c: pd.Series, subida_min=SUBIDA_MIN, rsi_banda=RSI_BANDA, separa=SEPARA, horiz=HORIZ, ret20_banda=None) -> list[dict]:
    c = c.dropna()
    r, sma50, ret1 = rsi(c), c.rolling(50).mean(), c.pct_change()
    ret20 = c.pct_change(20)
    lado = bool(c.iloc[-1] > sma50.iloc[-1]) if pd.notna(sma50.iloc[-1]) else True
    mask = (ret1 >= subida_min) & ((r - r.iloc[-1]).abs() <= rsi_banda) & ((c > sma50) == lado) & sma50.notna()
    if ret20_banda:
        mask &= (ret20 - ret20.iloc[-1]).abs() <= ret20_banda
    v, H, out, ult = c.to_numpy(float), max(horiz), [], -10**9
    for i in np.flatnonzero(mask.to_numpy()):
        if i >= len(v) - 1 or i - ult < separa or i + H >= len(v):
            continue
        ult = i
        f = v[i + 1:i + H + 1] / v[i] - 1
        out.append({"fecha": str(c.index[i].date()), "subida": round(float(ret1.iloc[i]), 4), "rsi": round(float(r.iloc[i]), 1),
                    **{f"ret_{h}d": round(float(f[h - 1]), 4) for h in horiz},
                    "max_5d": round(float(f[:5].max()), 4), "min_5d": round(float(f[:5].min()), 4),
                    "max_20d": round(float(f[:20].max()), 4), "min_20d": round(float(f[:20].min()), 4),
                    "devuelve_5d": bool((v[i + 1:i + 6] <= v[i - 1]).any())})
    return out


def resumen(eps: list[dict]) -> dict:
    if not eps:
        return {"n": 0}
    df = pd.DataFrame(eps)
    med = lambda k: round(float(df[k].median()), 4)  # noqa: E731
    p = lambda m: round(float(m.mean()), 3)  # noqa: E731
    return {"n": int(len(df)), **{f"ret_{h}d_mediana": med(f"ret_{h}d") for h in HORIZ},
            "P_ret_20d_pos": p(df["ret_20d"] > 0), "P_max20_5pct": p(df["max_20d"] >= .05), "P_max20_10pct": p(df["max_20d"] >= .10),
            "P_min20_menos5": p(df["min_20d"] <= -.05), "P_devuelve_5d": p(df["devuelve_5d"]),
            "max_20d_mediana": med("max_20d"), "min_20d_mediana": med("min_20d")}


def venta_anticipada(eps: list[dict], distancias=DISTANCIAS, h: int = 20) -> dict:
    """Regla de venta anticipada (23-dic-2026): con una venta límite a +d sobre el precio de hoy, cada caso parecido
    vende en +d si su máximo a h días llega, y si no queda en su retorno a h días. EV < 0 = esperar rinde menos que
    vender hoy. Solo cuenta con >= 30 casos."""
    out = {}
    for d in distancias:
        if not eps:
            out[f"{d:.3f}"] = {"n": 0}
            continue
        toca = [e[f"max_{h}d"] >= d for e in eps]
        vals = [d if t else e[f"ret_{h}d"] for t, e in zip(toca, eps)]
        no = [e[f"ret_{h}d"] for t, e in zip(toca, eps) if not t]
        out[f"{d:.3f}"] = {"n": len(eps), "P_toca": round(float(np.mean(toca)), 3), "EV_esperar": round(float(np.mean(vals)), 4),
                           "mediana_no_toca": round(float(np.median(no)), 4) if no else None,
                           "vender_hoy": bool(len(eps) >= 30 and np.mean(vals) < 0)}
    return out


def indicadores(df: pd.DataFrame) -> dict:
    c, v = df["Close"], df["Volume"]
    r, (m, s, h) = rsi(c), macd(c)
    w = c.resample("W-FRI").last()
    sma = {n: c.rolling(n).mean().iloc[-1] for n in (20, 50, 200)}
    ult = c.iloc[-1]
    velas = []
    for i in range(-15, 0):
        o, hi, lo, cl = (float(df[k].iloc[i]) for k in ("Open", "High", "Low", "Close"))
        rango = max(hi - lo, 1e-9)
        velas.append({"fecha": str(df.index[i].date()), "o": round(o, 2), "h": round(hi, 2), "l": round(lo, 2), "c": round(cl, 2),
                      "vol": int(v.iloc[i]), "cuerpo": round((cl - o) / rango, 2), "mecha_sup": round((hi - max(o, cl)) / rango, 2),
                      "ret": round(float(cl / c.iloc[i - 1] - 1), 4)})
    hi, lo = df["High"], df["Low"]
    mfm = ((c - lo) - (hi - c)) / (hi - lo).replace(0, np.nan)
    cmf20 = (mfm * v).rolling(20).sum() / v.rolling(20).sum()
    obv = (np.sign(c.diff()).fillna(0) * v).cumsum()
    up20 = v.iloc[-20:][c.diff().iloc[-20:] > 0].sum()
    dn20 = v.iloc[-20:][c.diff().iloc[-20:] < 0].sum()
    flujo = {"cmf20": round(float(cmf20.iloc[-1]), 3), "cmf20_hace5": round(float(cmf20.iloc[-6]), 3),
             "obv_20d_vs_vol": round(float((obv.iloc[-1] - obv.iloc[-21]) / v.iloc[-21:-1].sum()), 3),
             "vol_sube_vs_baja_20d": round(float(up20 / dn20), 2) if dn20 else None,
             "ret_20d": round(float(c.iloc[-1] / c.iloc[-21] - 1), 4), "ret_5d": round(float(c.iloc[-1] / c.iloc[-6] - 1), 4)}
    return {"precio": round(float(ult), 2), "fecha": str(df.index[-1].date()), "flujo": flujo, "rsi14": round(float(r.iloc[-1]), 1),
            "rsi14_ayer": round(float(r.iloc[-2]), 1), "rsi14_semanal": round(float(rsi(w).iloc[-1]), 1),
            "macd": round(float(m.iloc[-1]), 3), "macd_senal": round(float(s.iloc[-1]), 3), "macd_hist": round(float(h.iloc[-1]), 3),
            "macd_hist_5d": [round(float(x), 3) for x in h.iloc[-5:]],
            **{f"sma{n}": round(float(x), 2) for n, x in sma.items()}, **{f"vs_sma{n}": round(float(ult / x - 1), 4) for n, x in sma.items()},
            "max_52s": round(float(df["High"].iloc[-252:].max()), 2), "fecha_max_52s": str(df["High"].iloc[-252:].idxmax().date()),
            "max_hist": round(float(df["High"].max()), 2), "fecha_max_hist": str(df["High"].idxmax().date()),
            "min_20d": round(float(df["Low"].iloc[-20:].min()), 2), "max_20d": round(float(df["High"].iloc[-21:-1].max()), 2),
            "vol_rel_20d": round(float(v.iloc[-1] / v.iloc[-21:-1].mean()), 2), "atr14": round(float(
                pd.concat([df["High"] - df["Low"], (df["High"] - c.shift()).abs(), (df["Low"] - c.shift()).abs()], axis=1)
                .max(axis=1).rolling(14).mean().iloc[-1]), 2), "velas": velas}


def bajar_ohlc(t: str, start: str = "2010-01-01") -> pd.DataFrame | None:
    import yfinance as yf
    for i in range(3):
        try:
            d = yf.download(t, start=start, auto_adjust=True, progress=False, threads=False)
            if d is not None and len(d) > 260:
                if isinstance(d.columns, pd.MultiIndex):
                    d.columns = d.columns.get_level_values(0)
                return d[["Open", "High", "Low", "Close", "Volume"]].dropna()
        except Exception as e:  # noqa: BLE001
            print("reintento", t, i, type(e).__name__, str(e)[:100])
        time.sleep(3 * (i + 1))
    return None


def main(out_dir: str, tks: list[str]) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    res = {"generado": pd.Timestamp.utcnow().isoformat(), "subida_min": SUBIDA_MIN, "rsi_banda": RSI_BANDA, "ret20_banda": RET20_BANDA}
    for t in tks:
        df = bajar_ohlc(t)
        if df is None:
            res[t] = None
            continue
        eps = parecidos(df["Close"], ret20_banda=RET20_BANDA)
        res[t] = {"hoy": indicadores(df), "resumen": resumen(eps), "resumen_5a": resumen([e for e in eps if e["fecha"] >= "2021-12-01"]),
                  "venta_anticipada": venta_anticipada(eps),
                  "parecidos": eps}
    (out / "empuje.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    for t in tks:
        if res.get(t):
            print(t, json.dumps({k: res[t][k] for k in ("resumen", "resumen_5a")}), json.dumps({k: v for k, v in res[t]["hoy"].items() if k != "velas"}))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/empuje", sys.argv[2:] or ["META"])
