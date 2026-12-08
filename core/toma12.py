"""Prueba de la regla "vender en +12% y volver a comprar otra" (propuesta de Sergio, 8-dic-2026).

1. Por operación: para cada acción/cripto del universo y cada entrada posible (cada 5 días hábiles desde 2016),
   cuánto tarda en cerrar ≥ +12%, qué tan seguido cae −20% antes, y qué pasa si nunca llega.
2. Cartera de 10 lugares (Monte Carlo): cada lugar compra una acción al azar del universo; al cerrar ≥ +12% se vende
   y con todo el dinero se compra otra al azar (no repetida). Variantes: sin stop (la regla tal cual), con stop −12%,
   y comprar y mantener las mismas 10 del inicio. Se mide el rendimiento por año calendario, el compuesto, la caída
   máxima y cuánto del dinero queda atrapado en perdedoras.

Costos (supuestos declarados, no datos): 0.25% por compra y por venta, y 10% de impuesto sobre la ganancia realizada.
Sesgo: el universo son empresas elegidas hoy (posiciones y candidatas), así que todas sobrevivieron; eso favorece a
cualquier regla que espera a que las perdedoras se recuperen.

Datos: yfinance (precios ajustados). Uso: python -m core.toma12 OUT_DIR
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from core.nu import CANDIDATOS, POSICIONES, bajar

META, STOP, VENTANA, PASO = 0.12, -0.12, 252, 5
COSTO, ISR = 0.0025, 0.10
NO_ACCIONES = {"VT", "ACWI", "VXUS", "SPY", "RSP", "XLV", "XLP", "XLF", "XLI", "XLU", "XLE", "EWW", "EWZ", "INDA", "EWJ",
               "TLT", "IAU", "GLD"}
CRIPTO = ["BTC-USD", "ETH-USD", "DOGE-USD"]


def por_operacion(c: pd.Series, meta=META, caida=-0.20, ventana=VENTANA, paso=PASO) -> pd.DataFrame:
    """Una fila por entrada: días a +meta (NaN si no llega en la ventana), si tocó `caida` antes, retorno a la ventana."""
    v = c.dropna().to_numpy(float)
    filas = []
    for i in range(0, len(v) - ventana, paso):
        f = v[i + 1:i + 1 + ventana] / v[i] - 1
        arriba = np.flatnonzero(f >= meta)
        abajo = np.flatnonzero(f <= caida)
        d_up = int(arriba[0]) + 1 if len(arriba) else None
        d_dn = int(abajo[0]) + 1 if len(abajo) else None
        filas.append({"dias_meta": d_up, "caida_antes": d_dn is not None and (d_up is None or d_dn < d_up),
                      "ret_ventana": float(f[-1]), "min_ventana": float(f.min())})
    return pd.DataFrame(filas)


def resumen_ops(df: pd.DataFrame, meta=META, ventana=VENTANA) -> dict:
    if df.empty:
        return {}
    hit = df["dias_meta"].notna()
    # "Vender en +12% o a la ventana": gana meta si llegó; si no, lo que dio la ventana.
    regla = np.where(hit, meta, df["ret_ventana"])
    dias = np.where(hit, df["dias_meta"], ventana)
    out = {"n": int(len(df))}
    for h in (21, 63, 126, 252):
        out[f"P_meta_{h}d"] = round(float((df["dias_meta"] <= h).mean()), 3)
    out.update({
        "dias_mediana_si_llega": float(df.loc[hit, "dias_meta"].median()) if hit.any() else None,
        "P_caer_20_antes": round(float(df["caida_antes"].mean()), 3),
        "P_no_llega_1a": round(float((~hit).mean()), 3),
        "ret_si_no_llega_mediana": round(float(df.loc[~hit, "ret_ventana"].median()), 3) if (~hit).any() else None,
        "regla_ret_medio": round(float(regla.mean()), 4), "regla_dias_medio": round(float(dias.mean()), 1),
        "mantener_ret_medio": round(float(df["ret_ventana"].mean()), 4),
        "mantener_ret_mediana": round(float(df["ret_ventana"].median()), 4),
    })
    # Rendimiento anual implícito si el dinero se recicla al ritmo medio (cota optimista: ignora el tiempo muerto).
    out["regla_anual_implicito"] = round(float((1 + out["regla_ret_medio"]) ** (252 / out["regla_dias_medio"]) - 1), 3)
    return out


def cartera(P: pd.DataFrame, seed: int, lugares=10, meta=META, stop=None, mantener=False, costo=COSTO, isr=ISR):
    """Simula 10 lugares con capital 1. Devuelve (serie de valor diario, ventas, valor atrapado al final)."""
    rng = np.random.default_rng(seed)
    X = P.to_numpy(float)
    T, N = X.shape
    disponible = ~np.isnan(X)
    tk = np.full(lugares, -1)
    entrada = np.zeros(lugares)
    base = np.zeros(lugares)
    acc = np.zeros(lugares)

    def comprar(j, t, dinero):
        ok = np.flatnonzero(disponible[t])
        ok = np.setdiff1d(ok, tk[tk >= 0])
        k = int(rng.choice(ok))
        tk[j], entrada[j] = k, X[t, k]
        acc[j] = dinero * (1 - costo) / X[t, k]
        base[j] = dinero

    for j in range(lugares):
        comprar(j, 0, 1.0 / lugares)
    valor, ventas = np.zeros(T), 0
    for t in range(T):
        px = X[t, tk]
        px = np.where(np.isnan(px), entrada, px)  # respaldo; P viene con ffill desde que cotiza
        if not mantener:
            r = px / entrada - 1
            for j in np.flatnonzero((r >= meta) | ((r <= stop) if stop is not None else False)):
                bruto = acc[j] * px[j] * (1 - costo)
                neto = bruto - isr * max(0.0, bruto - base[j])
                ventas += 1
                comprar(j, t, neto)
                px[j] = X[t, tk[j]]
        valor[t] = float((acc * px).sum())
    px = X[-1, tk]
    atrapado = float((acc * px)[(px / entrada - 1) <= -0.20].sum() / valor[-1])
    return pd.Series(valor, index=P.index), ventas, atrapado


def anuales(v: pd.Series) -> pd.Series:
    fin = v.groupby(v.index.year).last()
    ini = pd.concat([pd.Series([v.iloc[0]], index=[fin.index[0]]), fin.iloc[:-1].set_axis(fin.index[1:])])
    return fin / ini - 1


def resumen_cartera(P: pd.DataFrame, semillas=200, **kw) -> dict:
    cagr, dd, ventas, atrap, años = [], [], [], [], []
    yrs = (P.index[-1] - P.index[0]).days / 365.25
    for s in range(semillas):
        v, n, a = cartera(P, s, **kw)
        cagr.append((v.iloc[-1] / v.iloc[0]) ** (1 / yrs) - 1)
        dd.append(float((v / v.cummax() - 1).min()))
        ventas.append(n / yrs)
        atrap.append(a)
        años.append(anuales(v))
    A = pd.concat(años, axis=1)
    completos = A.loc[[y for y in A.index if y not in (P.index[0].year, P.index[-1].year)]]
    q = lambda x, p: round(float(np.quantile(x, p)), 3)  # noqa: E731
    return {
        "cagr_mediana": q(cagr, .5), "cagr_p10": q(cagr, .1), "cagr_p90": q(cagr, .9),
        "caida_max_mediana": q(dd, .5), "ventas_por_año": round(float(np.median(ventas)), 1),
        "atrapado_perdedoras_final": q(atrap, .5),
        "año_mediana": round(float(np.nanmedian(completos.to_numpy())), 3),
        "P_año_mayor_50": round(float(np.nanmean(completos.to_numpy() > .5)), 3),
        "P_año_negativo": round(float(np.nanmean(completos.to_numpy() < 0)), 3),
        "por_año_mediana": {int(y): round(float(np.nanmedian(r)), 3) for y, r in A.iterrows()},
    }


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    acciones = [t for t in POSICIONES + CANDIDATOS if t not in NO_ACCIONES]
    D = bajar(acciones + ["SPY"] + CRIPTO, start="2016-01-01")
    res = {"generado": pd.Timestamp.utcnow().isoformat(), "supuestos": {"meta": META, "stop": STOP, "costo_lado": COSTO,
           "isr_ganancia": ISR, "universo_acciones": acciones, "cripto": CRIPTO,
           "sesgo": "universo elegido hoy (sobrevivientes)"}, "por_operacion": {}, "cartera": {}}
    # 1. Por operación
    grupos = {"acciones": [t for t in acciones if t in D], "cripto": [t for t in CRIPTO if t in D]}
    for g, tks in grupos.items():
        df = pd.concat([por_operacion(D[t]) for t in tks], ignore_index=True)
        res["por_operacion"][g] = resumen_ops(df)
    res["por_operacion"]["por_ticker"] = {t: resumen_ops(por_operacion(D[t])) for t in grupos["acciones"] + grupos["cripto"]}
    # 2. Cartera (solo acciones, días hábiles de bolsa)
    P = D[grupos["acciones"]].dropna(how="all").ffill()
    res["cartera"]["regla_12_sin_stop"] = resumen_cartera(P)
    res["cartera"]["regla_12_stop_12"] = resumen_cartera(P, stop=STOP)
    res["cartera"]["mantener_10_iniciales"] = resumen_cartera(P, mantener=True)
    res["cartera"]["regla_12_sin_costos"] = resumen_cartera(P, costo=0.0, isr=0.0)
    spy = D["SPY"].dropna()
    spy = spy[spy.index >= P.index[0]]
    yrs = (spy.index[-1] - spy.index[0]).days / 365.25
    a = anuales(spy)
    res["cartera"]["SPY"] = {"cagr": round(float((spy.iloc[-1] / spy.iloc[0]) ** (1 / yrs) - 1), 3),
                             "caida_max": round(float((spy / spy.cummax() - 1).min()), 3),
                             "por_año": {int(y): round(float(r), 3) for y, r in a.items()}}
    res["periodo"] = [str(P.index[0].date()), str(P.index[-1].date())]
    (out / "toma12.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps({k: res[k] for k in ("periodo", "cartera")}, ensure_ascii=False, indent=1)[:4000])
    print(json.dumps(res["por_operacion"]["acciones"], indent=1), json.dumps(res["por_operacion"]["cripto"], indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/toma12")
