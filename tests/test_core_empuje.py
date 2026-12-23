import numpy as np
import pandas as pd

import core.empuje as em


def test_rsi_limites():
    c = pd.Series(np.linspace(100, 200, 100))
    assert em.rsi(c).iloc[-1] > 99
    c2 = pd.Series(np.linspace(200, 100, 100))
    assert em.rsi(c2).iloc[-1] < 1


def test_parecidos_y_resumen():
    rng = np.random.default_rng(0)
    r = rng.normal(0.0005, 0.02, 1500)
    r[[300, 600, 900, 1200]] = 0.05
    c = pd.Series(100 * np.cumprod(1 + r), index=pd.bdate_range("2015-01-01", periods=1500))
    eps = em.parecidos(c, subida_min=0.03, rsi_banda=100.0)
    assert len(eps) >= 4 and all(e["subida"] >= 0.03 for e in eps)
    fechas = pd.to_datetime([e["fecha"] for e in eps])
    assert (np.diff(fechas.values).astype("timedelta64[D]").astype(int) >= 5).all()
    s = em.resumen(eps)
    assert s["n"] == len(eps) and 0 <= s["P_ret_20d_pos"] <= 1


def test_indicadores():
    n = 400
    idx = pd.bdate_range("2020-01-01", periods=n)
    c = pd.Series(np.linspace(50, 100, n), index=idx)
    df = pd.DataFrame({"Open": c * .99, "High": c * 1.01, "Low": c * .98, "Close": c, "Volume": 1000}, index=idx)
    h = em.indicadores(df)
    assert h["precio"] == 100 and h["vs_sma20"] > 0 and len(h["velas"]) == 15


def test_flujo_y_banda_ret20():
    n = 400
    idx = pd.bdate_range("2020-01-01", periods=n)
    c = pd.Series(np.linspace(50, 100, n), index=idx)
    df = pd.DataFrame({"Open": c * .99, "High": c * 1.01, "Low": c * .98, "Close": c, "Volume": 1000}, index=idx)
    h = em.indicadores(df)
    assert h["flujo"]["cmf20"] > 0 and h["flujo"]["vol_sube_vs_baja_20d"] is None
    rng = np.random.default_rng(1)
    c2 = pd.Series(100 * np.cumprod(1 + rng.normal(0.0005, 0.02, 1500)), index=pd.bdate_range("2015-01-01", periods=1500))
    todos = em.parecidos(c2, subida_min=0.0, rsi_banda=100.0)
    filtrados = em.parecidos(c2, subida_min=0.0, rsi_banda=100.0, ret20_banda=0.02)
    assert len(filtrados) < len(todos)
