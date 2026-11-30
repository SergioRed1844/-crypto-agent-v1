import numpy as np
import pandas as pd

import core.piso_rsi as pr


def _diario(c):
    idx = pd.date_range("2016-01-04", periods=len(c), freq="D")
    c = pd.Series(np.asarray(c, dtype=float), index=idx)
    return pd.DataFrame({"Close": c, "Low": c * 0.98})


def _ciclo():
    # sube, cae fuerte (RSI semanal bajo), sigue cayendo un poco, rebota
    return np.r_[np.linspace(100, 300, 700), np.linspace(300, 120, 300), np.linspace(120, 100, 120), np.linspace(100, 260, 500)]


def test_semanal_columnas_y_rsi():
    w = pr.semanal(_diario(_ciclo()))
    assert {"Close", "Low", "rsi", "dd", "mayer", "sma200s"} <= set(w.columns)
    assert w.index.dayofweek.unique().tolist() == [6]  # cierra en domingo, como Binance
    assert w.rsi.dropna().between(0, 100).all() and (w.dd <= 1e-12).all()


def test_episodio_detecta_caida_y_confirmacion():
    w = pr.semanal(_diario(_ciclo()))
    ep = pr.episodios(w)
    assert len(ep) == 1, ep
    e = ep[0]
    assert e["rsi"] <= 35 and e["caida_extra"] <= 0 and e["semanas_al_piso"] >= 0
    assert e["toco_100"] in (True, False)
    assert "confirmacion" in e and e["semanas_a_confirmar"] > 0
    r = pr.resumen_ep(ep)
    assert r["n"] == 1 and r["caida_extra"]["mediana"] == e["caida_extra"]


def test_episodio_no_se_repite_sin_reinicio():
    # dos caídas sin que el RSI pase de 45 entre ellas = un solo episodio
    c = np.r_[np.linspace(100, 300, 700), np.linspace(300, 120, 300), np.full(60, 125.0), np.linspace(125, 90, 120)]
    ep = pr.episodios(pr.semanal(_diario(c)))
    assert len(ep) == 1


def test_parecidas_estructura():
    w = pr.semanal(_diario(_ciclo()))
    p = pr.parecidas(w, rsi_rango=(0, 40), dd_rango=(-.9, -.3))
    assert p["n_semanas"] > 0 and 0 <= p["P_otro_-10_en_13s"] <= 1 and "por_anio" in p


def test_osos_detecta_caida_y_recuperacion():
    c = pd.Series(np.r_[np.linspace(10, 100, 50), np.linspace(100, 40, 30), np.linspace(40, 120, 60), np.linspace(120, 50, 20)],
                  index=pd.date_range("2018-01-01", periods=160))
    o = pr.osos(c)
    assert len(o) == 2 and o[0]["caida"] <= -0.5 and "dias_a_recuperar" in o[0]
    assert o[1].get("abierto") and o[1]["caida"] <= -0.5


def test_toco_en_13_semanas():
    w = pr.semanal(_diario(_ciclo()))
    e = pr.episodios(w)[0]
    assert e["toco_100_13s"] in (True, False) and (e["semanas_a_100"] is None or e["semanas_a_100"] >= 1)
