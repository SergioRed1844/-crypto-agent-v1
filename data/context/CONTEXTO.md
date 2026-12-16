# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-16T05:57:54Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.23 · riesgo de evento 0.16 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 700 BTC con ≥5 años (700 con ≥10); el input más viejo tenía 13.6 años.

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Decisión de política monetaria del BCE (con proyecciones del staff) | 2026-12-17T13:15:00Z | Política monetaria | 0.164 | 0.057 |
| Decisión del MPC del Banco de Inglaterra | 2026-12-17T12:00:00Z | Política monetaria | 0.114 | 0.042 |
| Reunión de política monetaria del BoJ (17-18 dic) | 2026-12-18T12:00:00Z | Política monetaria | 0.164 | 0.037 |
| Anuncio de política monetaria de Banxico (tasa objetivo 6.50% tras sep-2026) | 2026-12-17T19:00:00Z | Política monetaria | 0.114 | 0.031 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Circle planea abrir oficinas en Brasil para expandir sus stablecoins | 2026-12-14 | pro | +0.270 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.189 |
| Bitcoin se debilita ante vientos en contra macroeconómicos y temores de segurida | 2026-12-15 | anti | -0.185 |
| Oro y plata caen ante un 82% de probabilidades de subida de tipos de la Fed en e | 2026-12-16 | anti | -0.149 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.139 |
| GameStop liquida toda su posición en Bitcoin con una pérdida de 172 millones de  | 2026-12-09 | anti | -0.138 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.132 |
| Bitcoin cae bajo 45.000 dólares con transferencias en pérdidas a Binance de 14.6 | 2026-12-16 | anti | -0.124 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "refresh",
 "inicio": "2026-12-16T05:57:54Z",
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "n_cryptopanic": 0,
  "n_gdelt": 358,
  "titulares": 274,
  "eventos": 83,
  "metodo": "gemini",
  "agregados": 41,
  "propuestas_de_noticias": -6
 },
 "consenso_semana": [
  {
   "title": "Unemployment Rate",
   "country": "GBP",
   "date": "2026-12-15T02:00:00-05:00",
   "impact": "High",
   "forecast": "4.6%",
   "previous": "4.6%"
  },
  {
   "title": "Average Earnings Index 3m/y",
   "country": "GBP",
   "date": "2026-12-15T02:00:00-05:00",
   "impact": "Medium",
   "forecast": "3.4%",
   "previous": "3.6%"
  },
  {
   "title": "Core PPI m/m",
   "country": "USD",
   "date": "2026-12-15T08:30:00-05:00",
   "impact": "High",
   "forecast": "0.2%",
   "previous": "0.3%"
  },
  {
   "title": "PPI m/m",
   "country": "USD",
   "date": "2026-12-15T08:30:00-05:00",
   "impact": "High",
   "forecast": "-0.1%",
   "previous": "0.3%"
  },
  {
   "title": "CPI y/y",
   "country": "GBP",
   "date": "2026-12-16T02:00:00-05:00",
   "impact": "High",
   "forecast": "3.7%",
   "previous": "3.6%"
  },
  {
   "title": "French Flash Manufacturing PMI",
   "country": "EUR",
   "date": "2026-12-16T03:15:00-05:00",
   "impact": "Medium",
   "forecast": "47.9",
   "previous": "47.9"
  },
  {
   "title": "French Flash Services PMI",
   "country": "EUR",
   "date": "2026-12-16T03:15:00-05:00",
   "impact": "Medium",
   "forecast": "48.1",
   "previous": "46.6"
  },
  {
   "title": "German Flash Manufacturing PMI",
   "country": "EUR",
   "date": "2026-12-16T03:30:00-05:00",
   "impact": "Medium",
   "forecast": "54.8",
   "previous": "55.0"
  },
  {
   "title": "German Flash Services PMI",
   "country": "EUR",
   "date": "2026-12-16T03:30:00-05:00",
   "impact": "Medium",
   "forecast": "54.6",
   "previous": "54.0"
  },
  {
   "title": "Flash Manufacturing PMI",
   "country": "GBP",
   "date": "2026-12-16T04:30:00-05:00",
   "impact": "Medium",
   "forecast": "52.9",
   "previous": "52.7"
  },
  {
   "title": "Flash Services PMI",
   "country": "GBP",
   "date": "2026-12-16T04:30:00-05:00",
   "impact": "Medium",
   "forecast": "53.0",
   "previous": "52.0"
  },
  {
   "title": "Core Retail Sales m/m",
   "country": "USD",
   "date": "2026-12-16T08:30:00-05:00",
   "impact": "High",
   "forecast": "-0.1%",
   "previous": "0.6%"
  },
  {
   "title": "Retail Sales m/m",
   "country": "USD",
   "date": "2026-12-16T08:30:00-05:00",
   "impact": "High",
   "forecast": "0.0%",
   "previous": "0.2%"
  },
  {
   "title": "EU Economic Summit",
   "country": "EUR",
   "date": "2026-12-17T06:15:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "Monetary Policy Summary",
   "country": "GBP",
   "date": "2026-12-17T07:00:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "MPC Official Bank Rate Votes",
   "country": "GBP",
   "date": "2026-12-17T07:00:00-05:00",
   "impact": "High",
   "forecast": "5-0-4",
   "previous": "9-0-0"
  },
  {
   "title": "Official Bank Rate",
   "country": "GBP",
   "date": "2026-12-17T07:00:00-05:00",
   "impact": "High",
   "forecast": "4.25%",
   "previous": "4.00%"
  },
  {
   "title": "Main Refinancing Rate",
   "country": "EUR",
   "date": "2026-12-17T08:15:00-05:00",
   "impact": "High",
   "forecast": "2.90%",
   "previous": "2.65%"
  },
  {
   "title": "Monetary Policy Statement",
   "country": "EUR",
   "date": "2026-12-17T08:15:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "Philly Fed Manufacturing Index",
   "country": "USD",
   "date": "2026-12-17T08:30:00-05:00",
   "impact": "Medium",
   "forecast": "12.3",
   "previous": "6.3"
  },
  {
   "title": "ECB Press Conference",
   "country": "EUR",
   "date": "2026-12-17T08:45:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "BOJ Policy Rate",
   "country": "JPY",
   "date": "2026-12-17T22:30:00-05:00",
   "impact": "High",
   "forecast": "<1.50%",
   "previous": "<1.25%"
  },
  {
   "title": "Monetary Policy Statement",
   "country": "JPY",
   "date": "2026-12-17T22:30:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "BOJ Press Conference",
   "country": "JPY",
   "date": "2026-12-18T01:30:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "Retail Sales m/m",
   "country": "GBP",
   "date": "2026-12-18T02:00:00-05:00",
   "impact": "Medium",
   "forecast": "-0.3%",
   "previous": "0.7%"
  },
  {
   "title": "EU Economic Summit",
   "country": "EUR",
   "date": "2026-12-18T06:15:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "Revised UoM Consumer Sentiment",
   "country": "USD",
   "date": "2026-12-18T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "55.8",
   "previous": "55.7"
  },
  {
   "title": "Revised UoM Inflation Expectations",
   "country": "USD",
   "date": "2026-12-18T10:00:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": "3.5%"
  }
 ],
 "auditoria": {
  "status": "16 propuestas",
  "agregadas": 6
 },
 "calendario": {
  "events": 351,
  "eventos_a_futuro": 323,
  "por_status": {
   "confirmed": 194,
   "expected": 37,
   "speculative": 5,
   "proposed": 10,
   "scheduled_estimate": 77
  },
  "huecos": []
 },
 "macro_fuentes_ok": 2,
 "estudio_eventos": {
  "eventos": 258,
  "base_azar": {
   "mean_abs_z3_random": 0.753,
   "n_random": 4000
  }
 },
 "onchain": {
  "scanned": [
   980371,
   980377
  ],
  "calls": 153,
  "stopped": null,
  "nuevas": 0
 },
 "sheets": {
  "status": "sin SHEETS_WEBAPP_URL (opcional)"
 },
 "gemini": {
  "model": "gemini-3.8-flash",
  "ok": 9,
  "errors": []
 }
}
```
</details>
