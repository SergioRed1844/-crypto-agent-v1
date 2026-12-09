import numpy as np
import pandas as pd

import core.toma12 as tm


def _idx(n):
    return pd.bdate_range("2020-01-01", periods=n)


def test_por_operacion_sube_y_baja():
    sube = pd.Series(100 * 1.01 ** np.arange(400), index=_idx(400))
    df = tm.por_operacion(sube, ventana=252, paso=50)
    assert (df["dias_meta"] == 12).all()  # 1.01**12 = 1.1268 >= 1.12; 1.01**11 = 1.1157
    assert not df["caida_antes"].any()
    baja = pd.Series(100 * 0.99 ** np.arange(400), index=_idx(400))
    d2 = tm.por_operacion(baja, ventana=252, paso=50)
    assert d2["dias_meta"].isna().all() and d2["caida_antes"].all()
    r = tm.resumen_ops(df)
    assert r["P_meta_21d"] == 1.0 and abs(r["regla_ret_medio"] - 0.12) < 1e-12 and r["regla_dias_medio"] == 12


def test_cartera_vende_en_meta_y_mantener_no():
    n = 300
    X = {f"T{k}": 100 * (1 + 0.002 * (k + 1)) ** np.arange(n) for k in range(12)}
    P = pd.DataFrame(X, index=_idx(n))
    v, ventas, atr = tm.cartera(P, seed=1, lugares=10, costo=0, isr=0)
    assert ventas > 0 and v.iloc[-1] > 1.0 and atr == 0.0
    v2, ventas2, _ = tm.cartera(P, seed=1, lugares=10, mantener=True, costo=0, isr=0)
    assert ventas2 == 0 and v2.iloc[-1] > 1.0


def test_cartera_perdedoras_quedan_atrapadas():
    n = 300
    X = {f"B{k}": 100 * 0.997 ** np.arange(n) for k in range(12)}
    P = pd.DataFrame(X, index=_idx(n))
    v, ventas, atr = tm.cartera(P, seed=0, costo=0, isr=0)
    assert ventas == 0 and atr == 1.0 and v.iloc[-1] < 0.5
    v3, ventas3, _ = tm.cartera(P, seed=0, stop=-0.12, costo=0, isr=0)
    assert ventas3 > 0


def test_impuesto_y_costos_restan():
    n = 300
    X = {f"T{k}": 100 * 1.003 ** np.arange(n) for k in range(12)}
    P = pd.DataFrame(X, index=_idx(n))
    a, _, _ = tm.cartera(P, seed=2, costo=0, isr=0)
    b, _, _ = tm.cartera(P, seed=2)
    assert b.iloc[-1] < a.iloc[-1]


def test_anuales():
    idx = pd.bdate_range("2020-06-01", "2022-03-01")
    v = pd.Series(np.linspace(1, 2, len(idx)), index=idx)
    a = tm.anuales(v)
    assert list(a.index) == [2020, 2021, 2022] and (a > 0).all()


def test_limite_de_tiempo_vende():
    n = 300
    X = {f"F{k}": np.full(n, 100.0) for k in range(12)}
    P = pd.DataFrame(X, index=_idx(n))
    _, v0, _ = tm.cartera(P, seed=0, costo=0, isr=0)
    _, v1, _ = tm.cartera(P, seed=0, limite=63, costo=0, isr=0)
    assert v0 == 0 and v1 >= 10 * (n // 63 - 1)


def test_mitad_vende_dos_veces_y_conserva_valor():
    n = 300
    up = np.concatenate([100 * 1.01 ** np.arange(20), np.full(n - 20, 100 * 1.01 ** 19)])
    X = {f"M{k}": up for k in range(12)}
    P = pd.DataFrame(X, index=_idx(n))
    v, ventas, _ = tm.cartera(P, seed=0, mitad=True, costo=0, isr=0)
    # sube a +12% (vende la mitad en 1.01**12) y se queda en ~+20.8%: la otra mitad no toca 0% ni +25%
    assert ventas == 10 and abs(v.iloc[-1] - (0.5 * 1.01 ** 12 + 0.5 * 1.01 ** 19)) < 1e-9


def test_compensacion_de_perdidas():
    n = 200
    X = {f"L{k}": 100 * 0.999 ** np.arange(n) for k in range(12)}
    P = pd.DataFrame(X, index=_idx(n))
    a, _, _ = tm.cartera(P, seed=0, limite=50, costo=0, isr=0)
    b, _, _ = tm.cartera(P, seed=0, limite=50, costo=0, isr=0.10)
    assert b.iloc[-1] > a.iloc[-1]  # la pérdida realizada genera crédito
