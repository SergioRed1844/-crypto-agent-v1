"""NU a fondo y mapa de diversificación.

1. NU: precio, caída desde su máximo, volatilidad, beta al S&P y a Brasil (EWZ), correlación con el real (BRL=X),
   reacción a reportes, días parecidos a hoy (misma caída desde el máximo de 52 semanas) y fundamentales de yfinance.
2. Diversificación: rendimientos diarios de 1 y 3 años de las posiciones actuales y de candidatos (índices, sectores,
   países y empresas fuera del factor IA). Se publica la matriz de covarianza; los pesos de la cartera NO se publican
   (el cálculo con pesos se hace fuera del repositorio).

Datos: yfinance. Uso: python -m core.nu OUT_DIR
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

POSICIONES = ["UBER", "HWM", "LLY", "GOOG", "VRT", "NVDA", "AVGO", "MSFT", "META", "GLD", "SPCE"]
CANDIDATOS = ["NU", "SE", "DASH", "MELI", "VT", "ACWI", "VXUS", "SPY", "RSP", "XLV", "XLP", "XLF", "XLI", "XLU", "XLE",
              "EWW", "EWZ", "INDA", "EWJ", "BRK-B", "JPM", "V", "MA", "SPGI", "COST", "WMT", "KO", "PG", "JNJ", "ABBV",
              "ISRG", "TLT", "IAU"]
EXTRA = ["BRL=X", "MXN=X", "^GSPC"]


def bajar(tks: list[str], start: str = "2019-01-01") -> pd.DataFrame:
    import yfinance as yf
    out = {}
    for t in tks:
        for i in range(3):
            try:
                d = yf.download(t, start=start, auto_adjust=True, progress=False, threads=False)
                if d is not None and len(d) > 50:
                    out[t] = d["Close"].squeeze()
                    break
            except Exception as e:  # noqa: BLE001
                print("reintento", t, i, type(e).__name__, str(e)[:100])
            time.sleep(3 * (i + 1))
    return pd.DataFrame(out)


def caida_max(c: pd.Series) -> float:
    c = c.dropna()
    return float((c / c.cummax() - 1).min()) if len(c) else float("nan")


def stats(c: pd.Series, spy: pd.Series) -> dict:
    c = c.dropna()
    r = c.pct_change().dropna()
    rs = spy.pct_change().reindex(r.index).dropna()
    r1 = r.iloc[-252:]
    rs1 = rs.reindex(r1.index).dropna()
    r1 = r1.reindex(rs1.index)
    beta = float(r1.cov(rs1) / rs1.var()) if len(rs1) > 60 else None
    return {"ultimo": float(c.iloc[-1]), "ret_1a": float(c.iloc[-1] / c.iloc[-253] - 1) if len(c) > 253 else None,
            "vs_max52s": float(c.iloc[-1] / c.iloc[-252:].max() - 1), "vol_1a": float(r1.std() * np.sqrt(252)),
            "caida_max_3a": caida_max(c.iloc[-756:]), "beta_spy_1a": beta}


def parecidos(c: pd.Series, banda: float = .05, hs=(20, 60, 120)) -> dict:
    """Días con la misma caída desde el máximo de 52 semanas que hoy (±banda): retorno y caída mínima después."""
    c = c.dropna()
    dd = c / c.rolling(252, min_periods=120).max() - 1
    hoy = float(dd.iloc[-1])
    m = dd.between(hoy - banda, hoy + banda)
    res = {"dd_hoy": round(hoy, 3)}
    for h in hs:
        fut = c.shift(-h) / c - 1
        mn = pd.Series([c.iloc[i + 1:i + h + 1].min() / c.iloc[i] - 1 if i + h < len(c) else np.nan for i in range(len(c))],
                       index=c.index)
        x, y = fut[m].dropna(), mn[m].dropna()
        if len(x) >= 20:
            res[f"{h}d"] = {"n_dias": int(len(x)), "anios": sorted({int(t.year) for t in x.index}),
                            "mediana": round(float(x.median()), 3), "p10": round(float(x.quantile(.1)), 3),
                            "p90": round(float(x.quantile(.9)), 3), "positivos": round(float((x > 0).mean()), 2),
                            "caida_min_mediana": round(float(y.median()), 3), "P_caer_20": round(float((y <= -.20).mean()), 2)}
    return res


def reportes(tk: str, c: pd.Series) -> dict:
    import yfinance as yf
    try:
        ed = yf.Ticker(tk).get_earnings_dates(limit=24)
    except Exception as e:  # noqa: BLE001
        return {"error": f"{type(e).__name__}: {str(e)[:120]}"}
    if ed is None or ed.empty:
        return {"error": "sin fechas"}
    c = c.dropna()
    filas, prox = [], None
    hoy = pd.Timestamp.now(tz="UTC")
    for t, row in ed.iterrows():
        tt = pd.Timestamp(t)
        if tt.tzinfo is None:
            tt = tt.tz_localize("UTC")
        if tt > hoy:
            prox = str(tt.date()) if prox is None or str(tt.date()) < prox else prox
            continue
        d = tt.tz_convert(None).normalize()
        # NU reporta después del cierre: la reacción es el siguiente día hábil
        idx = c.index.searchsorted(d, side="right")
        if idx <= 0 or idx >= len(c):
            continue
        r = float(c.iloc[idx] / c.iloc[idx - 1] - 1)
        r5 = float(c.iloc[min(idx + 4, len(c) - 1)] / c.iloc[idx - 1] - 1)
        sorpresa = row.get("Surprise(%)") if hasattr(row, "get") else None
        filas.append({"fecha": str(d.date()), "dia_siguiente": round(r, 3), "5d": round(r5, 3),
                      "sorpresa_upa_pct": None if sorpresa is None or pd.isna(sorpresa) else float(sorpresa)})
    x = pd.DataFrame(filas)
    out = {"proximo": prox, "n": int(len(x)), "detalle": filas[:12]}
    if len(x):
        out.update({"mediana_dia": round(float(x.dia_siguiente.median()), 3),
                    "movimiento_medio_abs": round(float(x.dia_siguiente.abs().mean()), 3),
                    "positivos": round(float((x.dia_siguiente > 0).mean()), 2)})
    return out


def fundamentales(tk: str) -> dict:
    import yfinance as yf
    t = yf.Ticker(tk)
    out = {}
    try:
        info = t.info or {}
        for k in ("marketCap", "trailingPE", "forwardPE", "priceToBook", "returnOnEquity", "returnOnAssets",
                  "revenueGrowth", "earningsGrowth", "earningsQuarterlyGrowth", "profitMargins", "trailingEps",
                  "forwardEps", "targetMeanPrice", "targetLowPrice", "targetHighPrice", "recommendationMean",
                  "numberOfAnalystOpinions", "sharesOutstanding", "heldPercentInstitutions", "shortPercentOfFloat",
                  "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "bookValue"):
            if info.get(k) is not None:
                out[k] = info.get(k)
    except Exception as e:  # noqa: BLE001
        out["info_error"] = f"{type(e).__name__}: {str(e)[:120]}"
    try:
        q = t.quarterly_income_stmt
        if q is not None and not q.empty:
            filas = {}
            for k in ("Total Revenue", "Net Income", "Operating Income", "Diluted EPS"):
                if k in q.index:
                    filas[k] = {str(c.date()): (None if pd.isna(v) else float(v)) for c, v in q.loc[k].items()}
            out["trimestres"] = filas
    except Exception as e:  # noqa: BLE001
        out["trim_error"] = f"{type(e).__name__}: {str(e)[:120]}"
    try:
        ap = t.analyst_price_targets
        if ap:
            out["objetivos"] = {k: (float(v) if v is not None else None) for k, v in dict(ap).items()}
    except Exception as e:  # noqa: BLE001
        out["obj_error"] = f"{type(e).__name__}: {str(e)[:80]}"
    return out


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    tks = POSICIONES + CANDIDATOS + EXTRA
    px = bajar(tks)
    res: dict = {"generado": pd.Timestamp.now("UTC").isoformat(), "faltan": [t for t in tks if t not in px]}
    spy = px["SPY"]
    res["stats"] = {t: stats(px[t], spy) for t in POSICIONES + CANDIDATOS if t in px}
    nu = px["NU"].dropna()
    r = px.pct_change()
    r1 = r.iloc[-252:]
    res["nu"] = {"parecidos": parecidos(nu), "ipo_cierre_dia1": float(nu.iloc[0]), "fecha_inicio": str(nu.index[0].date()),
                 "max_hist": float(nu.max()), "fecha_max": str(nu.idxmax().date()), "vs_max_hist": float(nu.iloc[-1] / nu.max() - 1),
                 "beta_ewz_1a": float(r1.NU.cov(r1.EWZ) / r1.EWZ.var()),
                 "corr_brl_1a": float(r1.NU.corr(r1["BRL=X"])), "corr_mxn_1a": float(r1.NU.corr(r1["MXN=X"])),
                 "corr_1a": {t: round(float(r1.NU.corr(r1[t])), 2) for t in POSICIONES + ["SE", "MELI", "EWZ", "EWW", "XLF", "SPY", "DASH"] if t in r1}}
    res["nu"]["reportes"] = reportes("NU", nu)
    res["fund"] = {t: fundamentales(t) for t in ("NU", "SE", "DASH", "MELI")}
    # covarianzas para el cálculo con pesos (fuera del repo)
    tk_cov = [t for t in POSICIONES + CANDIDATOS if t in px]
    for etiqueta, n in (("1a", 252), ("3a", 756)):
        x = r[tk_cov].iloc[-n:]
        res[f"cov_{etiqueta}"] = {"tickers": tk_cov, "cov": x.cov().round(8).values.tolist(), "n": int(len(x))}
    (out / "nu.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps({k: res[k] for k in ("nu", "faltan")}, default=str)[:3000])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/nu")
