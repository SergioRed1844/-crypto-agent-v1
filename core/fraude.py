"""¿Qué tan seguido terminan mal los avisos de entrega tardía (NT 10-Q / NT 10-K) que revelan debilidad material?

Muestras (búsqueda de texto completo de EDGAR, 2001 a hoy):
  A. NT 10-Q / NT 10-K que mencionan "material weakness".
  B. Las que además mencionan "tone at the top" (debilidad del ambiente de control, como la de Nvidia).
  C. Las que además mencionan una investigación independiente o especial ("independent investigation",
     "special committee"): investigaciones del consejo, como la de Nvidia.
Para cada empresa, desde la fecha de su primer aviso de la muestra:
  - 8-K punto 4.02 (ya no confiar en estados financieros emitidos = reexpresión grande) en 24 meses.
  - 8-K punto 4.01 (cambio de auditor) en 24 meses.
  - Formas 25 / 25-NSE / 15 (deslistado o baja del registro) en 24 meses; 8-K 1.03 (quiebra).
  - Si entregó el reporte atrasado en 30 / 90 días.
  - Menciones de "Wells notice" (aviso de la SEC de que piensa demandar) en sus documentos de 36 meses.
  - Tamaño: valor de mercado flotante (dei:EntityPublicFloat) más cercano antes del aviso.
Datos: SEC EDGAR (efts.sec.gov y data.sec.gov). Uso: python -m core.fraude OUT_DIR
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pandas as pd
import requests

UA = {"User-Agent": "rebotes-research github-actions@users.noreply.github.com", "Accept-Encoding": "gzip, deflate"}
FTS = "https://efts.sec.gov/LATEST/search-index"
SUB = "https://data.sec.gov/submissions/CIK{:010d}.json"
SUBX = "https://data.sec.gov/submissions/{}"
FLOAT = "https://data.sec.gov/api/xbrl/companyconcept/CIK{:010d}/dei/EntityPublicFloat.json"
FIN_MUESTRA = "2024-12-31"  # para tener 24 meses de seguimiento
CONSULTAS = {
    "A_debilidad": '"material weakness"',
    "B_tone_at_top": '"material weakness" "tone at the top"',
    "C_investigacion": '"material weakness" "independent investigation"',
    "C2_comite_especial": '"material weakness" "special committee"',
}
_ultimo = [0.0]
_diag: list = []


def get(url: str, params: dict | None = None, tries: int = 4):
    for i in range(tries):
        espera = 0.13 - (time.time() - _ultimo[0])  # ≤ ~8 consultas por segundo (límite de la SEC: 10)
        if espera > 0:
            time.sleep(espera)
        _ultimo[0] = time.time()
        try:
            r = requests.get(url, params=params, headers=UA, timeout=30)
            if r.status_code == 200:
                return r.json()
            if len(_diag) < 12:
                _diag.append({"url": r.url[:200], "status": r.status_code, "cuerpo": r.text[:300]})
            if r.status_code in (403, 429, 503):
                time.sleep(2 * (i + 1))
                continue
            return None
        except (requests.RequestException, ValueError) as e:
            if len(_diag) < 12:
                _diag.append({"url": url[:200], "error": f"{type(e).__name__}: {str(e)[:200]}"})
            time.sleep(2 * (i + 1))
    return None


def buscar(q: str, forms: str = "NT 10-Q,NT 10-K", start: str = "2001-01-01", end: str = FIN_MUESTRA,
           ciks: str | None = None, maximo: int = 5000) -> list[dict]:
    out, desde = [], 0
    while desde < maximo:
        p = {"q": q, "dateRange": "custom", "startdt": start, "enddt": end, "from": desde}
        if forms:
            p["forms"] = forms
        if ciks:
            p["ciks"] = ciks
        js = get(FTS, p)
        if not js:
            break
        hits = js.get("hits", {}).get("hits", [])
        for h in hits:
            s = h.get("_source", {})
            out.append({"cik": int((s.get("ciks") or ["0"])[0]), "nombre": (s.get("display_names") or [""])[0],
                        "fecha": s.get("file_date"), "forma": s.get("form") or s.get("root_forms", [""])[0]})
        total = js.get("hits", {}).get("total", {}).get("value", 0)
        desde += len(hits)
        if not hits or desde >= total:
            break
    return out


def eventos_de(sub: dict) -> pd.DataFrame:
    """Une las listas de presentaciones (recientes y archivos viejos) en una tabla forma/fecha/puntos."""
    filas = []

    def agrega(bloque: dict):
        for f, d, it in zip(bloque.get("form", []), bloque.get("filingDate", []),
                            bloque.get("items", [""] * len(bloque.get("form", [])))):
            filas.append({"forma": f, "fecha": d, "puntos": it or ""})

    agrega(sub.get("filings", {}).get("recent", {}))
    for extra in sub.get("filings", {}).get("files", []):
        js = get(SUBX.format(extra["name"]))
        if js:
            agrega(js)
    x = pd.DataFrame(filas)
    if len(x):
        x["fecha"] = pd.to_datetime(x.fecha, errors="coerce")
    return x


def desenlace(ev: pd.DataFrame, t0: pd.Timestamp, forma_nt: str, dias: int = 730) -> dict:
    """Qué pasó después del aviso: reexpresión, cambio de auditor, deslistado, quiebra, entrega del reporte."""
    if ev is None or ev.empty:
        return {}
    v = ev[(ev.fecha > t0) & (ev.fecha <= t0 + pd.Timedelta(days=dias))]
    ocho = v[v.forma.str.startswith("8-K")]
    tiene = lambda p: bool(ocho.puntos.str.contains(p, regex=False).any())  # noqa: E731
    objetivo = "10-Q" if "10-Q" in forma_nt else "10-K"
    rep = ev[(ev.forma.isin([objetivo, objetivo + "/A"])) & (ev.fecha >= t0)].fecha
    dias_rep = int((rep.min() - t0).days) if len(rep) else None
    return {"reexpresion_402": tiene("4.02"), "cambio_auditor_401": tiene("4.01"), "quiebra_103": tiene("1.03"),
            "deslistado": bool(v.forma.isin(["25", "25-NSE", "15-12B", "15-12G", "15-15D", "15"]).any()),
            "dias_a_entregar": dias_rep,
            "entrego_30d": dias_rep is not None and dias_rep <= 30, "entrego_90d": dias_rep is not None and dias_rep <= 90}


def flotante(cik: int, t0: pd.Timestamp) -> float | None:
    js = get(FLOAT.format(cik))
    if not js:
        return None
    vals = []
    for unidad in js.get("units", {}).values():
        for u in unidad:
            try:
                vals.append((pd.Timestamp(u.get("end") or u.get("filed")), float(u["val"])))
            except (KeyError, ValueError, TypeError):
                pass
    antes = [v for d, v in sorted(vals) if d <= t0]
    return antes[-1] if antes else (sorted(vals)[0][1] if vals else None)


def wells(cik: int, t0: pd.Timestamp) -> bool | None:
    hits = buscar('"Wells notice"', forms="", start=str(t0.date()), end=str((t0 + pd.Timedelta(days=1095)).date()),
                  ciks=f"{cik:010d}", maximo=100)
    return None if hits is None else bool(hits)


def tasas(x: pd.DataFrame) -> dict:
    if x.empty:
        return {"n": 0}
    r = {"n": int(len(x))}
    for k in ("reexpresion_402", "cambio_auditor_401", "deslistado", "quiebra_103", "wells", "entrego_30d", "entrego_90d"):
        if k in x and x[k].notna().any():
            r[k] = round(float(x[k].dropna().astype(bool).mean()), 3)
            r[f"{k}_n"] = int(x[k].notna().sum())
    if {"reexpresion_402", "wells"} <= set(x.columns):
        y = x.dropna(subset=["wells"])
        r["reexpresion_y_wells"] = round(float((y.reexpresion_402.astype(bool) & y.wells.astype(bool)).mean()), 3) if len(y) else None
    return r


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    res: dict = {"generado": pd.Timestamp.now("UTC").isoformat(), "muestras": {}, "tasas": {}}
    empresas: dict[int, dict] = {}
    for clave, q in CONSULTAS.items():
        hits = buscar(q)
        res["muestras"][clave] = len(hits)
        print(clave, len(hits), _diag[-1:] if _diag else "", flush=True)
        for h in hits:
            if not h["cik"] or not h["fecha"]:
                continue
            e = empresas.setdefault(h["cik"], {"cik": h["cik"], "nombre": h["nombre"], "fecha": h["fecha"],
                                                "forma": h["forma"], "grupos": set()})
            if h["fecha"] < e["fecha"]:
                e.update({"fecha": h["fecha"], "forma": h["forma"]})
            e["grupos"].add(clave)
    # A puede ser enorme: se siguen todas las de B y C y una muestra de A de hasta 700 empresas
    especiales = [e for e in empresas.values() if e["grupos"] - {"A_debilidad"}]
    resto = [e for e in empresas.values() if e["grupos"] == {"A_debilidad"}]
    resto = pd.DataFrame(resto).sample(n=min(700, len(resto)), random_state=7).to_dict("records") if resto else []
    filas = []
    for e in especiales + resto:
        t0 = pd.Timestamp(e["fecha"])
        sub = get(SUB.format(e["cik"]))
        if not sub:
            continue
        ev = eventos_de(sub)
        d = desenlace(ev, t0, e["forma"])
        if not d:
            continue
        fila = {"cik": e["cik"], "nombre": e["nombre"], "fecha": e["fecha"], "forma": e["forma"],
                "grupos": sorted(e["grupos"]), "flotante": flotante(e["cik"], t0), **d}
        if e["grupos"] - {"A_debilidad"}:
            fila["wells"] = wells(e["cik"], t0)
        filas.append(fila)
    x = pd.DataFrame(filas)
    if not x.empty:
        x["grande"] = x.flotante >= 7e8
        x["mega"] = x.flotante >= 1e10
        for g in CONSULTAS:
            y = x[x.grupos.apply(lambda s: g in s)]
            res["tasas"][g] = {"todas": tasas(y), "grandes_700M": tasas(y[y.grande == True]),  # noqa: E712
                               "mega_10mil_M": tasas(y[y.mega == True])}  # noqa: E712
        bc = x[x.grupos.apply(lambda s: bool(set(s) - {"A_debilidad"}))]
        res["tasas"]["B_o_C"] = {"todas": tasas(bc), "grandes_700M": tasas(bc[bc.grande == True]),  # noqa: E712
                                 "mega_10mil_M": tasas(bc[bc.mega == True])}  # noqa: E712
        res["casos_grandes_B_C"] = bc[bc.grande == True].sort_values("flotante", ascending=False).head(60).to_dict("records")  # noqa: E712
    res["diagnostico"] = _diag
    (out / "fraude.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps(res["tasas"], default=str)[:3000])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/fraude")
