import numpy as np
import pandas as pd

import core.nu as nu


def _serie(n=900, seed=0):
    rng = np.random.default_rng(seed)
    return pd.Series(100 * np.exp(np.cumsum(rng.normal(0, .02, n))), index=pd.bdate_range("2021-12-09", periods=n))


def test_caida_max_y_stats():
    c = pd.Series([100, 120, 60, 90], index=pd.bdate_range("2024-01-01", periods=4))
    assert abs(nu.caida_max(c) - (-0.5)) < 1e-12
    s = nu.stats(_serie(), _serie(seed=1))
    assert s["vol_1a"] > 0 and s["caida_max_3a"] <= 0 and s["vs_max52s"] <= 0 and s["beta_spy_1a"] is not None


def test_parecidos_estructura():
    p = nu.parecidos(_serie(1500, 3), banda=.10)
    assert "dd_hoy" in p and p["dd_hoy"] <= 0
    for h in ("20d", "60d", "120d"):
        if h in p:
            assert 0 <= p[h]["positivos"] <= 1 and p[h]["caida_min_mediana"] <= 0
