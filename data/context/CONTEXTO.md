# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-15T05:43:40Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.15 · riesgo de evento 0.15 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 700 BTC con ≥5 años (700 con ≥10); el input más viejo tenía 13.6 años.

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Cumbre de Líderes del G20 en Miami | 2026-12-14T12:00:00Z | Geopolítica | 0.197 | 0.099 |
| Decisión de política monetaria del BCE (con proyecciones del staff) | 2026-12-17T13:15:00Z | Política monetaria | 0.165 | 0.021 |
| Decisión del MPC del Banco de Inglaterra | 2026-12-17T12:00:00Z | Política monetaria | 0.115 | 0.015 |
| Reunión de política monetaria del BoJ (17-18 dic) | 2026-12-18T12:00:00Z | Política monetaria | 0.165 | 0.013 |
| Anuncio de política monetaria de Banxico (tasa objetivo 6.50% tras sep-2026) | 2026-12-17T19:00:00Z | Política monetaria | 0.115 | 0.011 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.203 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.149 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.142 |
| La Fed cierra 2026 subiendo tipos y anticipa dos subidas más para 2027 | 2026-12-09 | anti | -0.108 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.101 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.100 |
| ETFs spot de Bitcoin en EE. UU. registraron salidas netas de 716 millones de dól | 2026-12-03 | anti | -0.076 |
| Trump exige recortes de tasas en correos a gobernadores de la Fed | 2026-12-09 | pro | +0.068 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-15T05:43:40Z",
 "onchain": {
  "scanned": [
   980233,
   980239
  ],
  "calls": 98,
  "stopped": null,
  "nuevas": 4
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 13,
  "eventos": 3,
  "urgentes": 0,
  "metodo": "gemini",
  "agregados": 0
 },
 "gemini": {
  "model": "gemini-3.8-flash",
  "ok": 1,
  "errors": []
 },
 "macro_fuentes_ok": 2
}
```
</details>
