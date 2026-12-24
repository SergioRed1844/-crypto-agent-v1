"""Navidad (24-dic-2026): ¿qué acciones suben en Navidad y en el "rally de Santa"?

Por año (desde 2005) y acción, cuatro ventanas alrededor del 25 de diciembre:
- navidad: cierre del último día antes del 25 -> cierre del primer día después (el "fin de semana" de Navidad).
- santa: cierre del último día antes del 25 -> cierre del 2.o día de enero (rally de Santa clásico).
- lunes_enero: apertura del primer día después del 25 -> cierre del 2.o día de enero (lo que se puede hacer este año).
- lunes_31dic: apertura del primer día después del 25 -> cierre del último día del año.
Estadísticas: años, mediana, promedio, % positivos, % que le gana al S&P 500 (SPY), peor año, y una prueba binomial de
"le gana al SPY" contra 50%. Muchas acciones a la vez = alguna sale bien por suerte: ver p_binom con cuidado.
Uso: python -m core.navidad OUT_DIR
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

TICKERS = ["SPY", "QQQ", "IWM", "UBER", "GOOG", "NVDA", "REGN", "MSFT", "MELI", "TOST", "NU", "META", "AAPL", "AMZN",
           "V", "MA", "AXP", "PYPL", "AFRM", "SOFI", "DASH", "SE", "NOW", "APP", "WMT", "COST", "TGT", "HD", "NKE",
           "LULU", "SHOP", "EBAY", "ETSY", "BKNG", "ABNB", "DIS", "NFLX", "SBUX", "MCD", "AMD", "AVGO", "TSM", "TSLA",
           "CRM", "ADBE", "INTU", "PLTR", "ORCL", "LLY", "HWM", "VRT", "CMG", "ROST", "TJX", "DECK"]
VENTANAS = ("navidad", "santa", "lunes_enero", "lunes_31dic")


def ventanas_anio(o: pd.Series, c: pd.Series, anio: int) -> dict | None:
    idx = c.dropna().index
    antes = idx[(idx < pd.Timestamp(anio, 12, 25)) & (idx >= pd.Timestamp(anio, 12, 1))]
    despues = idx[(idx > pd.Timestamp(anio, 12, 25)) & (idx <= pd.Timestamp(anio, 12, 31))]
    enero = idx[(idx >= pd.Timestamp(anio + 1, 1, 1)) & (idx <= pd.Timestamp(anio + 1, 1, 15))]
    if len(antes) == 0 or len(despues) == 0 or len(enero) < 2:
        return None
    a, d1, dfin, e2 = antes[-1], despues[0], despues[-1], enero[1]
    oa = o.get(d1, np.nan)
    if not np.isfinite(oa) or oa <= 0:
        return None
    return {"navidad": c[d1] / c[a] - 1, "santa": c[e2] / c[a] - 1, "lunes_enero": c[e2] / oa - 1, "lunes_31dic": c[dfin] / oa - 1}


def p_binom_mayor(k: int, n: int) -> float:
    """P(X >= k) con X ~ Binomial(n, 0.5)."""
    return float(sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n) if n else 1.0


def estadisticas(filas: dict[int, dict], spy: dict[int, dict]) -> dict:
    out = {}
    for w in VENTANAS:
        anios = sorted(a for a in filas if a in spy)
        r = np.array([filas[a][w] for a in anios])
        s = np.array([spy[a][w] for a in anios])
        if len(r) == 0:
            out[w] = {"n": 0}
            continue
        gana = int((r > s).sum())
        out[w] = {"n": int(len(r)), "mediana": round(float(np.median(r)), 4), "promedio": round(float(r.mean()), 4),
                  "P_pos": round(float((r > 0).mean()), 3), "P_gana_spy": round(gana / len(r), 3),
                  "p_binom": round(p_binom_mayor(gana, len(r)), 3), "peor": round(float(r.min()), 4),
                  "ultimos5": [round(float(x), 4) for x in r[-5:]]}
    return out


def bajar(tks: list[str], start="2004-12-01") -> tuple[pd.DataFrame, pd.DataFrame]:
    import yfinance as yf
    for i in range(3):
        try:
            d = yf.download(tks, start=start, auto_adjust=True, progress=False, threads=False, group_by="column")
            if d is not None and len(d):
                return d["Open"], d["Close"]
        except Exception as e:  # noqa: BLE001
            print("reintento", i, type(e).__name__, str(e)[:120])
        time.sleep(5 * (i + 1))
    raise SystemExit("sin datos")


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    O, C = bajar(TICKERS)
    ultimo = int(C.index[-1].year) - (0 if C.index[-1].month == 1 and C.index[-1].day > 10 else 1)
    por = {}
    for t in TICKERS:
        if t not in C:
            continue
        filas = {a: v for a in range(2005, ultimo + 1) if (v := ventanas_anio(O[t], C[t], a))}
        por[t] = filas
    spy = por["SPY"]
    res = {"generado": pd.Timestamp.utcnow().isoformat(), "anios": [2005, ultimo],
           "por_ticker": {t: estadisticas(f, spy) for t, f in por.items()},
           "spy_por_anio": {a: {w: round(v[w], 4) for w in VENTANAS} for a, v in spy.items()}}
    (out / "navidad.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    filas = sorted(((t, s["lunes_enero"]) for t, s in res["por_ticker"].items() if s["lunes_enero"].get("n", 0) >= 8),
                   key=lambda x: -x[1]["mediana"])
    for t, s in filas:
        print(t, s)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/navidad")
