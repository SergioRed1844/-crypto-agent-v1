# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-02T10:55:44Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: CAUTION** · sesgo -0.22 · riesgo de evento 0.18 · tamaño ×0.5 · compras permitidas

- Precaución: sesgo -0.22, alerta on-chain media
- Stablecoins -4.68% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| AI Act (tras el Digital Omnibus, vigente desde 27-jul-2026): termina la gracia d | 2026-12-02T12:00:00Z | Regulación tecnología / IA | 0.129 | 0.129 |
| Empleo EE.UU./NFP (nov-2026) | 2026-12-04T13:30:00Z | Dato macro | 0.404 | 0.053 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.506 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.372 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.364 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.355 |
| Empresas en EE.UU. obtienen reembolsos millonarios por aranceles de Trump | 2026-12-01 | pro | +0.252 |
| Las ofertas de empleo en EE. UU. suben a máximos desde 2024 | 2026-12-02 | anti | -0.220 |
| CZ reconoce complacencia en Binance tras hackeo de 6.300 millones de dólares | 2026-11-28 | anti | -0.212 |
| Inversores retiran 1.930 millones de dólares de ETFs de Bitcoin y Ethereum en un | 2026-11-29 | anti | -0.182 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "refresh",
 "inicio": "2026-12-02T10:55:44Z",
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "n_cryptopanic": 0,
  "n_gdelt": 120,
  "titulares": 70,
  "eventos": 15,
  "metodo": "gemini",
  "agregados": 7,
  "propuestas_de_noticias": 0
 },
 "consenso_semana": [
  {
   "title": "Spanish Parliamentary Election",
   "country": "EUR",
   "date": "2026-11-29T06:15:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "BOJ Gov Ueda Speaks",
   "country": "JPY",
   "date": "2026-11-29T20:05:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "German Prelim CPI m/m",
   "country": "EUR",
   "date": "2026-11-30T02:29:00-05:00",
   "impact": "Medium",
   "forecast": "-0.3%",
   "previous": "-0.2%"
  },
  {
   "title": "ECB President Lagarde Speaks",
   "country": "EUR",
   "date": "2026-11-30T09:30:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "ECB President Lagarde Speaks",
   "country": "EUR",
   "date": "2026-11-30T11:30:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "Core CPI Flash Estimate y/y",
   "country": "EUR",
   "date": "2026-12-01T05:00:00-05:00",
   "impact": "Medium",
   "forecast": "2.6%",
   "previous": "2.5%"
  },
  {
   "title": "CPI Flash Estimate y/y",
   "country": "EUR",
   "date": "2026-12-01T05:00:00-05:00",
   "impact": "Medium",
   "forecast": "3.8%",
   "previous": "4.0%"
  },
  {
   "title": "ISM Manufacturing PMI",
   "country": "USD",
   "date": "2026-12-01T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "55.0",
   "previous": "55.5"
  },
  {
   "title": "JOLTS Job Openings",
   "country": "USD",
   "date": "2026-12-01T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "7.44M",
   "previous": "7.52M"
  },
  {
   "title": "ECB President Lagarde Speaks",
   "country": "EUR",
   "date": "2026-12-02T03:40:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "ECB President Lagarde Speaks",
   "country": "EUR",
   "date": "2026-12-03T04:00:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "ISM Services PMI",
   "country": "USD",
   "date": "2026-12-03T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "54.6",
   "previous": "54.5"
  },
  {
   "title": "Average Hourly Earnings m/m",
   "country": "USD",
   "date": "2026-12-04T08:30:00-05:00",
   "impact": "High",
   "forecast": "0.3%",
   "previous": "0.4%"
  },
  {
   "title": "Non-Farm Employment Change",
   "country": "USD",
   "date": "2026-12-04T08:30:00-05:00",
   "impact": "High",
   "forecast": "92K",
   "previous": "165K"
  },
  {
   "title": "Unemployment Rate",
   "country": "USD",
   "date": "2026-12-04T08:30:00-05:00",
   "impact": "High",
   "forecast": "4.1%",
   "previous": "4.1%"
  },
  {
   "title": "Prelim UoM Consumer Sentiment",
   "country": "USD",
   "date": "2026-12-04T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "53.4",
   "previous": "51.0"
  },
  {
   "title": "Prelim UoM Inflation Expectations",
   "country": "USD",
   "date": "2026-12-04T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": "4.3%"
  }
 ],
 "auditoria": {
  "status": "13 propuestas",
  "agregadas": 6
 },
 "calendario": {
  "events": 360,
  "eventos_a_futuro": 329,
  "por_status": {
   "confirmed": 199,
   "proposed": 12,
   "speculative": 6,
   "expected": 38,
   "scheduled_estimate": 74
  },
  "huecos": []
 },
 "macro_fuentes_ok": 2,
 "estudio_eventos": {
  "eventos": 258,
  "base_azar": {
   "mean_abs_z3_random": 0.752,
   "n_random": 4000
  }
 },
 "onchain": {
  "scanned": [
   978461,
   978464
  ],
  "calls": 64,
  "stopped": null,
  "nuevas": 0
 },
 "sheets": {
  "status": "sin SHEETS_WEBAPP_URL (opcional)"
 },
 "gemini": {
  "model": "gemini-3.8-flash",
  "ok": 3,
  "errors": [
   "ReadTimeout",
   "ReadTimeout",
   "ReadTimeout",
   "ReadTimeout",
   "ReadTimeout"
  ]
 }
}
```
</details>
