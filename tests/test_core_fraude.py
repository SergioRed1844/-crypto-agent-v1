import pandas as pd

import core.fraude as fr


def _ev():
    return pd.DataFrame({"forma": ["NT 10-Q", "10-Q", "8-K", "8-K", "25-NSE"],
                         "fecha": pd.to_datetime(["2020-01-10", "2020-01-20", "2020-06-01", "2021-03-01", "2023-01-01"]),
                         "puntos": ["", "", "4.02,9.01", "4.01", ""]})


def test_desenlace_reexpresion_y_entrega():
    d = fr.desenlace(_ev(), pd.Timestamp("2020-01-10"), "NT 10-Q")
    assert d["reexpresion_402"] and d["cambio_auditor_401"]
    assert d["dias_a_entregar"] == 10 and d["entrego_30d"] and d["entrego_90d"]
    assert not d["deslistado"]  # el deslistado fue después de 24 meses


def test_tasas():
    x = pd.DataFrame({"reexpresion_402": [True, False, False, True], "wells": [True, None, False, False],
                      "entrego_30d": [True, True, False, True]})
    t = fr.tasas(x)
    assert t["n"] == 4 and t["reexpresion_402"] == 0.5 and t["wells"] == round(1 / 3, 3)
    assert t["reexpresion_y_wells"] == round(1 / 3, 3)
