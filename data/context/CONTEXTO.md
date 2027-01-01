# Contexto actual — CryptoAgent v4.2

Actualizado 2027-01-01T19:54:04Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: CAUTION** · sesgo -0.34 · riesgo de evento 0.36 · tamaño ×0.5 · compras permitidas

- Precaución: sesgo -0.34

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Entrada en vigor del marco CARF de la OCDE en segunda oleada de jurisdicciones | 2027-01-01T12:00:00Z | Regulación cripto | 0.279 | 0.14 |
| California (CPPA): empieza el cumplimiento obligatorio de las reglas de tecnolog | 2027-01-01T12:00:00Z | Regulación tecnología / IA | 0.129 | 0.129 |
| Fin del 119.º Congreso: si no se aprueban antes, CLARITY (H.R. 3633) y la ley de | 2027-01-03T17:00:00Z | Regulación cripto | 0.354 | 0.089 |
| EE.UU.: instalación del 120º Congreso | 2027-01-03T12:00:00Z | Cambio de gobierno | 0.137 | 0.07 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Fitch advierte aumento de riesgos crediticios globales en 2027 por IA e incertid | 2026-12-25 | anti | -0.240 |
| Ethereum proyecta actualización de seguridad para 2027 | 2026-12-29 | pro | +0.229 |
| Comité parlamentario afirma que India no está lista para una regulación integral | 2026-12-29 | anti | -0.186 |
| Corea del Norte robó un récord de 6.950 millones de dólares en cripto en 2026 | 2026-12-29 | anti | -0.175 |
| Trump califica a la Reserva Federal como el enemigo más peligroso de EE. UU. | 2026-12-29 | pro | +0.127 |
| Bitcoin cae por debajo de 50.000$ tras ataque militar de EE.UU. a Cuba | 2026-12-28 | anti | -0.116 |
| La Reserva Federal sube las tasas de interés para contener la inflación | 2026-12-29 | anti | -0.110 |
| Bitcoin cae bajo 50.000 dólares por restricciones de chips a China | 2026-12-28 | anti | -0.097 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "refresh",
 "inicio": "2027-01-01T19:54:04Z",
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "n_cryptopanic": 0,
  "n_gdelt": 300,
  "titulares": 187,
  "eventos": 44,
  "metodo": "palabras-clave",
  "agregados": 35,
  "propuestas_de_noticias": 0
 },
 "consenso_semana": [
  {
   "title": "President Trump Speaks",
   "country": "USD",
   "date": "2026-12-28T09:30:00-05:00",
   "impact": "Medium",
   "forecast": "",
   "previous": ""
  },
  {
   "title": "FOMC Meeting Minutes",
   "country": "USD",
   "date": "2026-12-30T14:00:00-05:00",
   "impact": "High",
   "forecast": "",
   "previous": ""
  }
 ],
 "auditoria": {
  "status": "Gemini sin respuesta",
  "agregadas": 0
 },
 "calendario": {
  "events": 334,
  "eventos_a_futuro": 312,
  "por_status": {
   "confirmed": 186,
   "proposed": 9,
   "scheduled_estimate": 77,
   "expected": 36,
   "speculative": 4
  },
  "huecos": []
 },
 "macro_fuentes_ok": 2,
 "estudio_eventos": {
  "eventos": 258,
  "base_azar": {
   "mean_abs_z3_random": 0.754,
   "n_random": 4000
  }
 },
 "onchain": {
  "scanned": [
   982657,
   982659
  ],
  "calls": 23,
  "stopped": null,
  "nuevas": 0
 },
 "sheets": {
  "status": "sin SHEETS_WEBAPP_URL (opcional)"
 },
 "gemini": {
  "model": "gemini-3.8-flash",
  "ok": 0,
  "errors": [
   "HTTP 402 RESOURCE_EXHAUSTED: Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also m",
   "HTTP 402 RESOURCE_EXHAUSTED: Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also m",
   "HTTP 402 RESOURCE_EXHAUSTED: Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also m",
   "HTTP 402 RESOURCE_EXHAUSTED: Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also m",
   "HTTP 402 RESOURCE_EXHAUSTED: Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also m",
   "HTTP 402 RESOURCE_EXHAUSTED: Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also m"
  ]
 }
}
```
</details>
