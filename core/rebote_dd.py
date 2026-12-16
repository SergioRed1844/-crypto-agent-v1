"""¿Vuelve a subir? Episodios de tecnológicas grandes con caída de su máximo parecida a la de NVDA hoy (16-dic-2026).

Episodio = primer día con caída desde el máximo histórico (cierres ajustados) dentro de BANDA, después de haber estado
arriba de REARME. Por episodio: cuánto tardó en subir +META_PCT (lo que le falta a NVDA para regresar al costo de
Sergio), si volvió al máximo previo, la caída adicional máxima y retornos a 3/6/12/24 meses. Incluye empresas que no se
recuperaron en años (INTC, CSCO, IBM) para no contar solo ganadoras; aun así, todas siguen listadas (sesgo de
sobreviviente). Datos: yfinance. Uso: python -m core.rebote_dd OUT_DIR
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from core.nu import bajar

TICKERS = ["NVDA", "AMD", "AVGO", "MSFT", "META", "GOOG", "AMZN", "AAPL", "ORCL", "QCOM", "TXN", "MU", "INTC", "CSCO",
           "IBM", "NFLX", "ADBE", "CRM", "TSM", "ASML"]
BANDA = (-0.55, -0.43)
REARME = -0.30
META_PCT = 0.39


def episodios(c: pd.Series, banda=BANDA, rearme=REARME, meta=META_PCT) -> list[dict]:
    c = c.dropna()
    dd = c / c.cummax() - 1
    armado, out = True, []
    v, idx = c.to_numpy(float), c.index
    for i in range(len(v)):
        if dd.iloc[i] > rearme:
            armado = True
        if armado and banda[0] <= dd.iloc[i] <= banda[1]:
            armado = False
            f = v[i + 1:] / v[i] - 1
            maxprev = c.cummax().iloc[i]
            up = np.flatnonzero(f >= meta)
            back = np.flatnonzero(v[i + 1:] >= maxprev)
            h = {f"ret_{m}m": (round(float(f[d - 1]), 3) if len(f) >= d else None)
                 for m, d in ((3, 63), (6, 126), (12, 252), (24, 504))}
            out.append({"fecha": str(idx[i].date()), "precio": round(float(v[i]), 4), "caida": round(float(dd.iloc[i]), 3),
                        "dias_a_meta": int(up[0]) + 1 if len(up) else None,
                        "dias_a_maximo": int(back[0]) + 1 if len(back) else None,
                        "caida_extra_12m": round(float(f[:252].min()), 3) if len(f) else None,
                        "caida_extra_total": round(float(f[: (int(up[0]) + 1) if len(up) else len(f)].min()), 3) if len(f) else None,
                        "dias_disponibles": int(len(f)), **h})
    return out


def resumen(eps: list[dict]) -> dict:
    df = pd.DataFrame(eps)
    if df.empty:
        return {"n": 0}
    madur = df[df["dias_disponibles"] >= 504]
    q = lambda s: round(float(s.dropna().median()), 3) if s.notna().any() else None  # noqa: E731
    return {
        "n": int(len(df)), "n_con_2_anios": int(len(madur)),
        "P_meta_12m": round(float((madur["dias_a_meta"] <= 252).mean()), 3) if len(madur) else None,
        "P_meta_24m": round(float((madur["dias_a_meta"] <= 504).mean()), 3) if len(madur) else None,
        "P_meta_nunca_hasta_hoy": round(float(df["dias_a_meta"].isna().mean()), 3),
        "P_otro_20_en_12m": round(float((df["caida_extra_12m"] <= -0.20).mean()), 3),
        "caida_extra_12m_mediana": q(df["caida_extra_12m"]),
        "ret_6m_mediana": q(df["ret_6m"]), "ret_12m_mediana": q(df["ret_12m"]), "ret_24m_mediana": q(df["ret_24m"]),
        "dias_a_meta_mediana": q(df["dias_a_meta"]),
    }


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    D = bajar(TICKERS, start="1995-01-01")
    res = {"generado": pd.Timestamp.utcnow().isoformat(), "banda": BANDA, "rearme": REARME, "meta": META_PCT,
           "por_ticker": {}, "hoy": {}}
    todos = []
    for t in TICKERS:
        if t not in D:
            continue
        c = D[t].dropna()
        eps = episodios(c)
        res["por_ticker"][t] = eps
        todos += [{**e, "ticker": t} for e in eps]
        res["hoy"][t] = {"precio": round(float(c.iloc[-1]), 2), "caida_desde_max": round(float(c.iloc[-1] / c.max() - 1), 3),
                         "max": round(float(c.max()), 2), "fecha_max": str(c.idxmax().date())}
    res["resumen_todos"] = resumen(todos)
    res["resumen_sin_nvda"] = resumen([e for e in todos if e["ticker"] != "NVDA"])
    res["resumen_nvda"] = resumen([e for e in todos if e["ticker"] == "NVDA"])
    (out / "rebote_dd.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({k: res[k] for k in ("resumen_todos", "resumen_sin_nvda", "resumen_nvda")}, indent=1))
    print(json.dumps(res["por_ticker"].get("NVDA"), indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/rebote_dd")
