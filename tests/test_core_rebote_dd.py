import numpy as np
import pandas as pd

import core.rebote_dd as rd


def test_episodio_que_se_recupera():
    v = np.concatenate([np.linspace(100, 200, 50), np.linspace(200, 100, 50), np.linspace(100, 220, 600)])
    c = pd.Series(v, index=pd.bdate_range("2000-01-03", periods=len(v)))
    eps = rd.episodios(c)
    assert len(eps) == 1
    e = eps[0]
    assert -0.55 <= e["caida"] <= -0.43 and e["dias_a_meta"] is not None and e["dias_a_maximo"] is not None
    r = rd.resumen(eps)
    assert r["n"] == 1 and r["P_meta_nunca_hasta_hoy"] == 0.0


def test_episodio_que_no_se_recupera_y_rearme():
    v = np.concatenate([np.linspace(100, 200, 50), np.linspace(200, 90, 50), np.full(600, 90.0)])
    c = pd.Series(v, index=pd.bdate_range("2000-01-03", periods=len(v)))
    eps = rd.episodios(c)
    assert len(eps) == 1 and eps[0]["dias_a_meta"] is None and eps[0]["dias_a_maximo"] is None
    assert rd.resumen(eps)["P_meta_nunca_hasta_hoy"] == 1.0
