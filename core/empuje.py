"""Empuje (17-dic-2026): ¿cuánto más puede subir una acción que ya va en verde?

Indicadores de impulso de hoy (RSI 14 diario y semanal, MACD, promedios de 20/50/200 días, volumen, velas) y qué pasó
después en días parecidos de su propia historia. Día parecido: subida del día >= SUBIDA_MIN, RSI 14 a +-RSI_BANDA del
de hoy y del mismo lado del promedio de 50 días; se toma uno por racha (separación mínima SEPARA días). Por día
parecido guarda el retorno a 5/10/20 días y el máximo y mínimo dentro de 5 y 20 días, para medir cualquier umbral.
El último día (hoy, a medio día si el mercado está abierto) no se cuenta. Datos: yfinance (ajustados).
Uso: python -m core.empuje OUT_DIR TICKER [TICKER...]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

SUBIDA_MIN = 0.03
RSI_BANDA = 8.0
SEPARA = 5
HORIZ = (5, 10, 20)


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


def parecidos(c: pd.Series, subida_min=SUBIDA_MIN, rsi_banda=RSI_BANDA, separa=SEPARA, horiz=HORIZ) -> list[dict]:
    c = c.dropna()
    r, sma50, ret1 = rsi(c), c.rolling(50).mean(), c.pct_change()
    lado = bool(c.iloc[-1] > sma50.iloc[-1]) if pd.notna(sma50.iloc[-1]) else True
    mask = (ret1 >= subida_min) & ((r - r.iloc[-1]).abs() <= rsi_banda) & ((c > sma50) == lado) & sma50.notna()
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
    return {"precio": round(float(ult), 2), "fecha": str(df.index[-1].date()), "rsi14": round(float(r.iloc[-1]), 1),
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
    res = {"generado": pd.Timestamp.utcnow().isoformat(), "subida_min": SUBIDA_MIN, "rsi_banda": RSI_BANDA}
    for t in tks:
        df = bajar_ohlc(t)
        if df is None:
            res[t] = None
            continue
        eps = parecidos(df["Close"])
        res[t] = {"hoy": indicadores(df), "resumen": resumen(eps), "resumen_5a": resumen([e for e in eps if e["fecha"] >= "2021-12-01"]),
                  "parecidos": eps}
    (out / "empuje.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    for t in tks:
        if res.get(t):
            print(t, json.dumps({k: res[t][k] for k in ("resumen", "resumen_5a")}), json.dumps({k: v for k, v in res[t]["hoy"].items() if k != "velas"}))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/empuje", sys.argv[2:] or ["META"])
