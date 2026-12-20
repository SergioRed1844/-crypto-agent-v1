# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-20T18:47:33Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.14 · riesgo de evento 0.03 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 2,941 BTC con ≥5 años (2,941 con ≥10); el input más viejo tenía 10.8 años.

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Ingreso y gasto personal / PCE EE.UU. (nov-2026) | 2026-12-23T13:30:00Z | Dato macro | 0.279 | 0.019 |
| PIB EE.UU. 3T-2026 (estimación tercera) | 2026-12-23T13:30:00Z | Dato macro | 0.204 | 0.014 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Circle planea abrir oficinas en Brasil para expandir sus stablecoins | 2026-12-14 | pro | +0.172 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.137 |
| Bitcoin se debilita ante vientos en contra macroeconómicos y temores de segurida | 2026-12-15 | anti | -0.134 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.100 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.096 |
| GameStop liquida toda su posición en Bitcoin con una pérdida de 172 millones de  | 2026-12-09 | anti | -0.088 |
| El oro cae a mínimos de dos semanas ante el alza del dólar y temores a la Fed | 2026-12-16 | anti | -0.069 |
| Elizabeth Warren mantiene postura crítica frente a inversores de Bitcoin | 2026-12-04 | anti | -0.061 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-20T18:47:33Z",
 "onchain": {
  "scanned": [
   980960,
   980967
  ],
  "calls": 116,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 3,
  "eventos": 0,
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
