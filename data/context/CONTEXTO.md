# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-17T02:06:09Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.38 · riesgo de evento 0.34 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 500 BTC con ≥5 años (500 con ≥10); el input más viejo tenía 15.5 años.
- Stablecoins -2.04% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Decisión de política monetaria del BCE (con proyecciones del staff) | 2026-12-17T13:15:00Z | Política monetaria | 0.164 | 0.132 |
| Decisión del MPC del Banco de Inglaterra | 2026-12-17T12:00:00Z | Política monetaria | 0.114 | 0.097 |
| Reunión de política monetaria del BoJ (17-18 dic) | 2026-12-18T12:00:00Z | Política monetaria | 0.164 | 0.085 |
| Anuncio de política monetaria de Banxico (tasa objetivo 6.50% tras sep-2026) | 2026-12-17T19:00:00Z | Política monetaria | 0.114 | 0.072 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Circle planea abrir oficinas en Brasil para expandir sus stablecoins | 2026-12-14 | pro | +0.248 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.178 |
| Bitcoin se debilita ante vientos en contra macroeconómicos y temores de segurida | 2026-12-15 | anti | -0.174 |
| Precios al productor subyacentes en EE. UU. suben por choque energético | 2026-12-16 | anti | -0.164 |
| El oro cae a mínimos de dos semanas ante el alza del dólar y temores a la Fed | 2026-12-16 | anti | -0.144 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.131 |
| GameStop liquida toda su posición en Bitcoin con una pérdida de 172 millones de  | 2026-12-09 | anti | -0.127 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.125 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-17T02:06:09Z",
 "onchain": {
  "scanned": [
   980495,
   980499
  ],
  "calls": 191,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 18,
  "eventos": 4,
  "urgentes": 1,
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
