# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-16T09:19:44Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.30 · riesgo de evento 0.18 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 700 BTC con ≥5 años (700 con ≥10); el input más viejo tenía 13.6 años.

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Decisión de política monetaria del BCE (con proyecciones del staff) | 2026-12-17T13:15:00Z | Política monetaria | 0.164 | 0.066 |
| Decisión del MPC del Banco de Inglaterra | 2026-12-17T12:00:00Z | Política monetaria | 0.114 | 0.048 |
| Reunión de política monetaria del BoJ (17-18 dic) | 2026-12-18T12:00:00Z | Política monetaria | 0.164 | 0.042 |
| Anuncio de política monetaria de Banxico (tasa objetivo 6.50% tras sep-2026) | 2026-12-17T19:00:00Z | Política monetaria | 0.114 | 0.036 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Circle planea abrir oficinas en Brasil para expandir sus stablecoins | 2026-12-14 | pro | +0.266 |
| Precios al productor subyacentes en EE. UU. suben por choque energético | 2026-12-16 | anti | -0.232 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.187 |
| Bitcoin se debilita ante vientos en contra macroeconómicos y temores de segurida | 2026-12-15 | anti | -0.183 |
| Oro y plata caen ante un 82% de probabilidades de subida de tipos de la Fed en e | 2026-12-16 | anti | -0.145 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.137 |
| GameStop liquida toda su posición en Bitcoin con una pérdida de 172 millones de  | 2026-12-09 | anti | -0.136 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.131 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-16T09:19:44Z",
 "onchain": {
  "scanned": [
   980386,
   980389
  ],
  "calls": 125,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 12,
  "eventos": 5,
  "urgentes": 3,
  "metodo": "gemini",
  "agregados": 1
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
