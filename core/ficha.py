"""Ficha rápida de una o varias empresas para las 7 pruebas: precio y caídas, días parecidos, reacción a reportes,
fundamentales, caja, deuda, flujo libre, dilución, y correlación con las posiciones y con el factor IA.

Uso: python -m core.ficha OUT_DIR TICKER [TICKER ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from core.nu import POSICIONES, bajar, fundamentales, parecidos, reportes, stats

IA = ["HWM", "VRT", "NVDA", "AVGO"]
REF = ["SPY", "SMH", "IWM"]


def dilucion(acciones: pd.Series) -> float | None:
    """Cambio anual del número de acciones entre la observación más vieja y la más nueva (fechas como índice)."""
    s = acciones.dropna().sort_index()
    if len(s) < 2 or s.iloc[0] <= 0:
        return None
    anios = (s.index[-1] - s.index[0]).days / 365.25
    if anios <= 0:
        return None
    return float((s.iloc[-1] / s.iloc[0]) ** (1 / anios) - 1)


def balance(tk: str) -> dict:
    import yfinance as yf
    t = yf.Ticker(tk)
    out: dict = {}
    filas = {"bs": ("quarterly_balance_sheet", ["Cash Cash Equivalents And Short Term Investments", "Cash And Cash Equivalents",
                                               "Total Debt", "Ordinary Shares Number", "Stockholders Equity"]),
             "cf": ("quarterly_cashflow", ["Free Cash Flow", "Operating Cash Flow", "Capital Expenditure",
                                           "Stock Based Compensation"]),
             "is": ("quarterly_income_stmt", ["Total Revenue", "Gross Profit", "Operating Income", "Net Income"])}
    for clave, (attr, ks) in filas.items():
        try:
            q = getattr(t, attr)
            if q is None or q.empty:
                continue
            for k in ks:
                if k in q.index:
                    out[f"{clave}:{k}"] = {str(c.date()): (None if pd.isna(v) else float(v)) for c, v in q.loc[k].items()}
        except Exception as e:  # noqa: BLE001
            out[f"{clave}_error"] = f"{type(e).__name__}: {str(e)[:100]}"
    acc = out.get("bs:Ordinary Shares Number")
    if acc:
        out["dilucion_anual"] = dilucion(pd.Series({pd.Timestamp(k): v for k, v in acc.items()}))
    return out


def main(out_dir: str, tks: list[str]) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    px = bajar(tks + POSICIONES + REF)
    r = px.pct_change().iloc[-252:]
    ia = r[[t for t in IA if t in r]].mean(axis=1)
    res: dict = {"generado": pd.Timestamp.now("UTC").isoformat(), "faltan": [t for t in tks if t not in px]}
    for t in tks:
        if t not in px:
            continue
        c = px[t].dropna()
        res[t] = {"stats": stats(c, px["SPY"]), "inicio_datos": str(c.index[0].date()),
                  "max_hist": float(c.max()), "fecha_max": str(c.idxmax().date()), "vs_max_hist": float(c.iloc[-1] / c.max() - 1),
                  "min_52s": float(c.iloc[-252:].min()), "ret_5d": float(c.iloc[-1] / c.iloc[-6] - 1),
                  "ret_20d": float(c.iloc[-1] / c.iloc[-21] - 1),
                  "parecidos": parecidos(c), "reportes": reportes(t, c), "fund": fundamentales(t), "balance": balance(t),
                  "corr_1a": {p: round(float(r[t].corr(r[p])), 2) for p in POSICIONES + REF if p in r},
                  "corr_factor_ia": round(float(r[t].corr(ia)), 2),
                  "beta_smh_1a": round(float(r[t].cov(r["SMH"]) / r["SMH"].var()), 2),
                  "beta_iwm_1a": round(float(r[t].cov(r["IWM"]) / r["IWM"].var()), 2)}
    (out / "ficha.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps({t: res[t]["stats"] for t in tks if t in res}, default=str)[:2000])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or ["OUST"])
