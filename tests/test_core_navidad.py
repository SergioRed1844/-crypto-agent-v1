import numpy as np
import pandas as pd

import core.navidad as nv


def _serie():
    idx = pd.bdate_range("2019-12-01", "2020-01-20")
    idx = idx[idx != pd.Timestamp(2019, 12, 25)]
    c = pd.Series(np.arange(len(idx), dtype=float) + 100, index=idx)
    o = c - 0.5
    return o, c


def test_ventanas():
    o, c = _serie()
    w = nv.ventanas_anio(o, c, 2019)
    a, d1 = pd.Timestamp(2019, 12, 24), pd.Timestamp(2019, 12, 26)
    assert abs(w["navidad"] - (c[d1] / c[a] - 1)) < 1e-12
    e2 = pd.Timestamp(2020, 1, 2)
    assert abs(w["santa"] - (c[e2] / c[a] - 1)) < 1e-12
    assert abs(w["lunes_enero"] - (c[e2] / o[d1] - 1)) < 1e-12
    assert abs(w["lunes_31dic"] - (c[pd.Timestamp(2019, 12, 31)] / o[d1] - 1)) < 1e-12


def test_binom_y_estadisticas():
    assert abs(nv.p_binom_mayor(10, 10) - 1 / 1024) < 1e-12 and nv.p_binom_mayor(0, 5) == 1.0
    filas = {a: {w: 0.02 for w in nv.VENTANAS} for a in range(2010, 2020)}
    spy = {a: {w: 0.01 for w in nv.VENTANAS} for a in range(2010, 2020)}
    s = nv.estadisticas(filas, spy)["santa"]
    assert s["n"] == 10 and s["P_gana_spy"] == 1.0 and s["mediana"] == 0.02
