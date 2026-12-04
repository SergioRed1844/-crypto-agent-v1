"""¿Ya se puede comprar cripto o todavía es probable que siga bajando?

1. Episodios de RSI semanal ≤35 (BTC desde 2014, ETH y DOGE desde 2017): desde el primer cierre semanal ≤35,
   cuánto más cayó, en cuántas semanas tocó fondo y cuánto rendía a 13/26/52 semanas. También: comprar en el primer
   cierre ≤35 contra esperar la confirmación (RSI semanal >50 o cierre arriba del promedio de 200 semanas).
2. Semanas parecidas a hoy (RSI semanal 30–38 y 40–65% debajo del máximo): caída adicional y retorno.
3. Probabilidad de tocar los niveles del plan en 7/30/90 días (días con volatilidad parecida).
4. Estado de hoy: Binance (precio, mínimo y máximo del día, Mayer, RSI diario y semanal), Fear & Greed, stablecoins,
   DVOL y funding de Deribit, y libros de Bitso.

Datos: yfinance (historia), data-api.binance.vision, alternative.me, DefiLlama, Deribit y Bitso.
Uso: python -m core.piso_rsi OUT_DIR
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from core.cripto_mv import UA, dvol, fear_greed, stablecoins
from core.semana import prob_tocar
from core.velas_cripto import get, klines, rsi

MONEDAS = {"BTC-USD": "BTCUSDT", "ETH-USD": "ETHUSDT", "DOGE-USD": "DOGEUSDT"}
NIVELES = {"BTC-USD": [57300, 55130, 52500, 50000, 45000],
           "ETH-USD": [1603, 1538, 1500, 1400, 1350, 1260],
           "DOGE-USD": [0.0508, 0.048, 0.0465, 0.040, 0.035]}
BITSO = ["eth_mxn", "doge_usd", "btc_mxn", "usd_mxn"]
UMBRAL, REINICIO, SALIDA = 35.0, 45.0, 50.0
CALENTAMIENTO = 30  # semanas mínimas de historia para confiar en el RSI semanal


# ---------------------------------------------------------------- estudio
def semanal(d: pd.DataFrame) -> pd.DataFrame:
    """Velas semanales (lunes a domingo, como Binance) a partir de diarias con columnas Close y Low."""
    w = pd.DataFrame({"Close": d.Close.resample("W-SUN").last(), "Low": d.Low.resample("W-SUN").min()}).dropna()
    mayer = (d.Close / d.Close.rolling(200, min_periods=200).mean()).resample("W-SUN").last()
    w["rsi"] = rsi(w.Close)
    w["dd"] = w.Close / w.Close.cummax() - 1
    w["mayer"] = mayer.reindex(w.index)
    w["sma200s"] = w.Close.rolling(200, min_periods=200).mean()
    return w


def episodios(w: pd.DataFrame, umbral: float = UMBRAL, reinicio: float = REINICIO, salida: float = SALIDA,
              h: int = 52) -> list[dict]:
    """Un episodio empieza en el primer cierre semanal con RSI ≤ umbral después de que el RSI estuvo > reinicio.
    Mide desde ese cierre: piso de las siguientes `h` semanas, semanas hasta el piso, retornos y el precio de la
    confirmación (primer cierre con RSI > salida o arriba del promedio de 200 semanas)."""
    c, lo, r = w.Close, w.Low, w.rsi
    filas, armado = [], True
    for i in range(len(w)):
        if i < CALENTAMIENTO or np.isnan(r.iloc[i]):
            continue
        if r.iloc[i] > reinicio:
            armado = True
        if not (armado and r.iloc[i] <= umbral):
            continue
        armado = False
        p0 = float(c.iloc[i])
        fut = lo.iloc[i + 1:i + h + 1]
        f = {"inicio": str(w.index[i].date()), "cierre": p0, "rsi": round(float(r.iloc[i]), 1),
             "dd_max": round(float(w.dd.iloc[i]), 3),
             "mayer": None if np.isnan(w.mayer.iloc[i]) else round(float(w.mayer.iloc[i]), 2),
             "semanas_futuras": int(len(fut))}
        if len(fut):
            j = int(np.argmin(fut.values))
            f.update({"piso": float(fut.iloc[j]), "fecha_piso": str(fut.index[j].date()),
                      "caida_extra": round(float(fut.iloc[j] / p0 - 1), 3), "semanas_al_piso": j + 1})
            if f["caida_extra"] > 0:  # el cierre de inicio quedó como piso: no hubo caída adicional
                f.update({"caida_extra": 0.0, "semanas_al_piso": 0})
        for k in (4, 13, 26, 52):
            f[f"ret_{k}s"] = round(float(c.iloc[i + k] / p0 - 1), 3) if i + k < len(c) else None
        for x in (-.10, -.125, -.20, -.30):
            k = int(-x * 1000)
            hit = np.flatnonzero(fut.values <= p0 * (1 + x)) if len(fut) else np.array([])
            f[f"toco_{k}"] = bool(len(hit)) if len(fut) else None
            f[f"semanas_a_{k}"] = int(hit[0]) + 1 if len(hit) else None
            f[f"toco_{k}_13s"] = bool(len(hit) and hit[0] < 13) if len(fut) >= 13 else None
        conf = None
        for k in range(i + 1, min(i + 105, len(w))):
            sma = w.sma200s.iloc[k]
            if r.iloc[k] > salida and (np.isnan(sma) or c.iloc[k] > sma):
                conf = k
                break
        if conf is not None:
            f.update({"confirmacion": str(w.index[conf].date()), "semanas_a_confirmar": conf - i,
                      "precio_confirmacion_vs_inicio": round(float(c.iloc[conf] / p0 - 1), 3)})
        f["semanas_rsi_bajo_13s"] = int((r.iloc[i:i + 13] <= umbral).sum())
        filas.append(f)
    return filas


def resumen_ep(ep: list[dict]) -> dict:
    x = pd.DataFrame([e for e in ep if e.get("semanas_futuras", 0) >= 13])
    if x.empty:
        return {"n": 0}
    res = {"n": int(len(x))}
    for k in ("caida_extra", "semanas_al_piso", "ret_13s", "ret_26s", "ret_52s", "precio_confirmacion_vs_inicio"):
        if k in x and x[k].notna().any():
            v = x[k].dropna().astype(float)
            res[k] = {"mediana": round(float(v.median()), 3), "min": round(float(v.min()), 3),
                      "max": round(float(v.max()), 3), "n": int(len(v))}
    for k in ("ret_13s", "ret_26s", "ret_52s"):
        if k in x and x[k].notna().any():
            res[f"{k}_positivos"] = round(float((x[k].dropna() > 0).mean()), 2)
    for k in ("toco_100", "toco_125", "toco_200", "toco_300", "toco_100_13s", "toco_125_13s", "toco_200_13s", "toco_300_13s"):
        if k in x and x[k].notna().any():
            res[k] = round(float(x[k].dropna().astype(bool).mean()), 2)
    if "semanas_a_125" in x and x.semanas_a_125.notna().any():
        res["semanas_a_125_mediana"] = float(x.semanas_a_125.dropna().median())
    if "precio_confirmacion_vs_inicio" in x and x.precio_confirmacion_vs_inicio.notna().any():
        res["confirmacion_mas_cara"] = round(float((x.precio_confirmacion_vs_inicio.dropna() > 0).mean()), 2)
    return res


def parecidas(w: pd.DataFrame, rsi_rango=(30, 38), dd_rango: tuple | None = None, banda: float = .12) -> dict:
    """Todas las semanas con RSI y caída desde el máximo parecidos a hoy (se traslapan: se agrupan por año).
    Sin dd_rango usa la caída de la última semana ± `banda`."""
    c, lo = w.Close, w.Low
    if dd_rango is None:
        d0 = float(w.dd.iloc[-1])
        dd_rango = (max(d0 - banda, -1.0), d0 + banda)
    m = w.rsi.between(*rsi_rango) & w.dd.between(*dd_rango)
    m.iloc[:CALENTAMIENTO] = False
    filas = []
    for t in w.index[m]:
        i = w.index.get_loc(t)
        if i + 13 >= len(w):
            continue
        f = {"semana": t, "anio": t.year,
             "min_4s": lo.iloc[i + 1:i + 5].min() / c.iloc[i] - 1, "min_13s": lo.iloc[i + 1:i + 14].min() / c.iloc[i] - 1,
             "min_26s": lo.iloc[i + 1:i + 27].min() / c.iloc[i] - 1,
             "ret_13s": c.iloc[i + 13] / c.iloc[i] - 1,
             "ret_26s": c.iloc[i + 26] / c.iloc[i] - 1 if i + 26 < len(c) else np.nan,
             "ret_52s": c.iloc[i + 52] / c.iloc[i] - 1 if i + 52 < len(c) else np.nan}
        filas.append(f)
    if not filas:
        return {"n_semanas": 0}
    x = pd.DataFrame(filas)
    res = {"n_semanas": int(len(x)), "anios": sorted(int(a) for a in x.anio.unique()),
           "rango_dd": [round(dd_rango[0], 3), round(dd_rango[1], 3)]}
    for k in ("min_4s", "min_13s", "min_26s", "ret_13s", "ret_26s", "ret_52s"):
        v = x[k].dropna()
        if len(v):
            res[k] = {"mediana": round(float(v.median()), 3), "p25": round(float(v.quantile(.25)), 3),
                      "p75": round(float(v.quantile(.75)), 3), "pos": round(float((v > 0).mean()), 2), "n": int(len(v))}
    res["P_otro_-10_en_13s"] = round(float((x.min_13s <= -.10).mean()), 2)
    res["P_otro_-20_en_26s"] = round(float((x.min_26s <= -.20).mean()), 2)
    res["por_anio"] = {str(a): {"semanas": int(len(g)), "min_26s_med": round(float(g.min_26s.median()), 3),
                                "ret_52s_med": None if g.ret_52s.isna().all() else round(float(g.ret_52s.median()), 3)}
                       for a, g in x.groupby("anio")}
    return res


def osos(c: pd.Series, umbral: float = -.50) -> list[dict]:
    """Caídas ≥50% desde un máximo histórico (cierres diarios): máximo, piso, caída y días; la última puede seguir abierta."""
    out, pico, tp, piso, tpiso, en = [], float(c.iloc[0]), c.index[0], None, None, False
    for t, v in c.items():
        v = float(v)
        if v >= pico:
            if en:
                out.append({"maximo": round(pico, 2), "fecha_max": str(tp.date()), "piso": round(piso, 2),
                            "fecha_piso": str(tpiso.date()), "caida": round(piso / pico - 1, 3),
                            "dias_al_piso": (tpiso - tp).days, "dias_a_recuperar": (t - tp).days})
            pico, tp, piso, tpiso, en = v, t, None, None, False
            continue
        if piso is None or v < piso:
            piso, tpiso = v, t
        if v / pico - 1 <= umbral:
            en = True
    if en:
        out.append({"maximo": round(pico, 2), "fecha_max": str(tp.date()), "piso": round(piso, 2),
                    "fecha_piso": str(tpiso.date()), "caida": round(piso / pico - 1, 3),
                    "dias_al_piso": (tpiso - tp).days, "abierto": True, "dias_desde_max": (c.index[-1] - tp).days,
                    "hoy_vs_max": round(float(c.iloc[-1]) / pico - 1, 3)})
    return out


# ---------------------------------------------------------------- hoy
def hoy_binance(sym: str) -> dict:
    d = klines(sym, "1d", 1000)
    h = klines(sym, "1h", 72)
    w = klines(sym, "1w", 300)
    if d.empty:
        return {"error": "sin velas"}
    ahora = pd.Timestamp.now("UTC").tz_localize(None)
    cerr = w[w.index + pd.Timedelta(days=7) <= ahora]
    rw = rsi(cerr.c)
    c = d.c
    r = {"precio": float(c.iloc[-1]), "min_hoy": float(d.l.iloc[-1]), "max_hoy": float(d.h.iloc[-1]),
         "vs_ayer": float(c.iloc[-1] / c.iloc[-2] - 1), "vs_7d": float(c.iloc[-1] / c.iloc[-8] - 1),
         "mayer": round(float(c.iloc[-1] / c.rolling(200).mean().iloc[-1]), 3),
         "rsi_diario": round(float(rsi(c).iloc[-1]), 1),
         "rsi_sem_cerrado": round(float(rw.iloc[-1]), 1), "rsi_sem_previos": [round(float(v), 1) for v in rw.iloc[-6:-1]],
         "rsi_sem_en_curso": round(float(rsi(w.c).iloc[-1]), 1),
         "cierre_semana": float(cerr.c.iloc[-1]), "semana": str(cerr.index[-1].date()),
         "sma200s": float(cerr.c.rolling(200).mean().iloc[-1]) if len(cerr) >= 200 else None,
         "min_30d": float(d.l.iloc[-30:].min()), "fecha_min_30d": str(d.l.iloc[-30:].idxmin().date()),
         "vol20": round(float(np.log(c).diff().iloc[-20:].std() * np.sqrt(365)), 3),
         "volumen_7d_vs_30d": round(float(d.qv.iloc[-7:].mean() / d.qv.iloc[-37:-7].mean()), 2)}
    if not h.empty:
        r["ult_48h"] = {"min": float(h.l.iloc[-48:].min()), "max": float(h.h.iloc[-48:].max()),
                        "hora_min_utc": str(h.l.iloc[-48:].idxmin())}
    return r


def deribit() -> dict:
    res = {}
    for cur in ("BTC", "ETH"):
        js = get("https://www.deribit.com/api/v2/public/ticker", {"instrument_name": f"{cur}-PERPETUAL"})
        if js and "result" in js:
            t = js["result"]
            res[cur] = {"funding_8h": t.get("funding_8h"), "open_interest_usd": t.get("open_interest"),
                        "mark": t.get("mark_price")}
    return res


def bitso() -> dict:
    out = {}
    for b in BITSO:
        js = get("https://api.bitso.com/v3/ticker/", {"book": b})
        if js and js.get("payload"):
            out[b] = {k: js["payload"].get(k) for k in ("last", "bid", "ask", "high", "low", "created_at")}
    return out


def bitso_minimos(desde: str = "2026-11-30") -> dict:
    """Mínimo por hora en Bitso desde una fecha (para saber si se llenaron órdenes límite) y horas debajo de cada nivel."""
    niveles = {"eth_mxn": [31280, 30690, 29560, 29000, 26560, 25100, 24790, 23430],
               "doge_usd": [0.048, 0.0465, 0.040, 0.035], "pepe_usd": [0.000002], "btc_mxn": []}
    ini = int(pd.Timestamp(desde, tz="UTC").value // 1_000_000)
    out = {}
    for libro, nv in niveles.items():
        o = get("https://bitso.com/api/v3/ohlc", {"book": libro, "time_bucket": 3600, "start": ini,
                                                  "end": int(time.time() * 1000)}, tries=2)
        pl = (o or {}).get("payload")
        if not isinstance(pl, list) or not pl:
            out[libro] = {"error": str(o)[:200]}
            continue
        try:
            lows = [(float(v.get("min_rate") or v.get("low")), int(v.get("bucket_start_time"))) for v in pl if isinstance(v, dict)]
            m = min(lows)
            out[libro] = {"min": m[0], "cuando_utc": str(pd.Timestamp(m[1], unit="ms")), "velas": len(lows),
                          "horas_en_o_debajo": {str(n): sum(1 for x, _ in lows if x <= n) for n in nv}}
        except (TypeError, ValueError) as e:
            out[libro] = {"error": f"{type(e).__name__}: {e}", "muestra": pl[:1]}
    return out


def soxl() -> dict:
    """SOXL (3x chips): precio, caída desde el máximo, peor caída de 3 años y qué pasó a 20/60/120 días cuando SOXX
    (el índice sin apalancar) estaba igual de abajo de su máximo de 52 semanas que hoy."""
    import yfinance as yf
    d = {}
    for t in ("SOXL", "SOXX"):
        x = yf.download(t, start="2011-01-01", auto_adjust=True, progress=False, threads=False)
        if x is None or x.empty:
            return {"error": f"sin datos de {t}"}
        d[t] = x["Close"].squeeze().dropna()
    s, u = d["SOXL"], d["SOXX"].reindex(d["SOXL"].index).ffill()
    dd_u = u / u.rolling(252, min_periods=60).max() - 1
    hoy_dd = float(dd_u.iloc[-1])
    r = {"soxl": float(s.iloc[-1]), "fecha": str(s.index[-1].date()), "soxl_vs_max52s": round(float(s.iloc[-1] / s.iloc[-252:].max() - 1), 3),
         "soxx_vs_max52s": round(hoy_dd, 3), "soxl_peor_caida_3a": round(float((s.iloc[-756:] / s.iloc[-756:].cummax() - 1).min()), 3),
         "soxl_vol20": round(float(np.log(s).diff().iloc[-20:].std() * np.sqrt(252)), 2),
         "soxl_5d": round(float(s.iloc[-1] / s.iloc[-6] - 1), 3), "soxl_20d": round(float(s.iloc[-1] / s.iloc[-21] - 1), 3)}
    m = dd_u.between(hoy_dd - .05, hoy_dd + .05)
    for h in (20, 60, 120):
        fut = s.shift(-h) / s - 1
        mn = pd.Series([s.iloc[i + 1:i + h + 1].min() / s.iloc[i] - 1 if i + h < len(s) else np.nan for i in range(len(s))], index=s.index)
        x, y = fut[m].dropna(), mn[m].dropna()
        if len(x) > 30:
            r[f"{h}d"] = {"n_dias": int(len(x)), "anios": sorted({int(t.year) for t in x.index}), "mediana": round(float(x.median()), 3),
                          "p10": round(float(x.quantile(.1)), 3), "p90": round(float(x.quantile(.9)), 3),
                          "positivos": round(float((x > 0).mean()), 2), "caida_min_mediana": round(float(y.median()), 3),
                          "P_caer_30": round(float((y <= -.30).mean()), 2)}
    return r


def historia(tks: list[str]) -> dict[str, pd.DataFrame]:
    """Un ticker a la vez y con reintentos (la caché de yfinance a veces se bloquea con descargas en paralelo)."""
    import yfinance as yf
    out = {}
    for t in tks:
        for i in range(4):
            try:
                d = yf.download(t, start="2014-09-01", auto_adjust=True, progress=False, threads=False)
                if d is not None and len(d) > 400:
                    out[t] = pd.DataFrame({"Close": d["Close"].squeeze(), "Low": d["Low"].squeeze()}).dropna()
                    break
            except Exception as e:  # noqa: BLE001
                print("reintento", t, i, type(e).__name__, str(e)[:120])
            time.sleep(8 * (i + 1))
    return out


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    res: dict = {"generado": pd.Timestamp.now("UTC").isoformat(), "hoy": {}, "episodios": {}, "resumen": {},
                 "parecidas": {}, "prob_tocar": {}}
    for tk, sym in MONEDAS.items():
        res["hoy"][tk] = hoy_binance(sym)
    hist = historia(list(MONEDAS))
    for tk, d in hist.items():
        hoy = pd.Timestamp.now("UTC").tz_localize(None).normalize()
        w = semanal(d[d.index < hoy - pd.Timedelta(days=hoy.day_of_week)])  # solo semanas cerradas (hasta el domingo)
        ep = episodios(w)
        res["episodios"][tk] = ep
        res["resumen"][tk] = resumen_ep(ep)
        res["parecidas"][tk] = parecidas(w)
        res["ultima_semana_yf"] = {**res.get("ultima_semana_yf", {}), tk: {"semana": str(w.index[-1].date()),
                                   "cierre": float(w.Close.iloc[-1]), "rsi": round(float(w.rsi.iloc[-1]), 1)}}
        if tk == "BTC-USD":
            res["osos_btc"] = osos(d.Close)
        p = float(d.Close.iloc[-1])
        x = d[d.index >= "2018-01-01"]
        res["prob_tocar"][tk] = {f"{n}d": prob_tocar(x, NIVELES[tk], n, p) for n in (7, 30, 90)}
    fg = fear_greed()
    if len(fg):
        res["fear_greed"] = {"hoy": float(fg.iloc[-1]), "fecha": str(fg.index[-1].date()),
                             "ult_14": [float(v) for v in fg.iloc[-14:]]}
    st = stablecoins()
    if len(st) > 31:
        res["stablecoins"] = {"total": float(st.iloc[-1]), "cambio_7d": float(st.iloc[-1] / st.iloc[-8] - 1),
                              "cambio_30d": float(st.iloc[-1] / st.iloc[-31] - 1)}
    dv = dvol()
    if len(dv) > 31:
        res["dvol"] = {"hoy": float(dv.iloc[-1]), "hace_7d": float(dv.iloc[-8]), "hace_30d": float(dv.iloc[-31])}
    res["deribit"] = deribit()
    res["bitso"] = bitso()
    res["bitso_minimos"] = bitso_minimos()
    try:
        res["soxl"] = soxl()
    except Exception as e:  # noqa: BLE001
        res["soxl"] = {"error": f"{type(e).__name__}: {str(e)[:150]}"}
    (out / "piso.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps({k: res[k] for k in ("hoy", "resumen")}, default=str)[:4000])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/piso")
