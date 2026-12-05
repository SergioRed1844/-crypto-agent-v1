import pandas as pd

import core.ficha as fi


def test_dilucion_anual():
    s = pd.Series([100.0, 110.0, 121.0], index=pd.to_datetime(["2024-12-31", "2025-12-31", "2026-12-31"]))
    d = fi.dilucion(s)
    assert d is not None and abs(d - 0.10) < 0.002


def test_dilucion_sin_datos():
    assert fi.dilucion(pd.Series([5.0], index=pd.to_datetime(["2026-01-01"]))) is None
