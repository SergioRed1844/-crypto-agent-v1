# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-10T01:30:22Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.33 · riesgo de evento 0.59 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 2,525 BTC con ≥5 años (2,525 con ≥10); el input más viejo tenía 15.1 años.
- Stablecoins -2.86% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Vence la resolución continua (CR) FY2027: riesgo de cierre de gobierno | 2026-12-11T12:00:00Z | Fiscal / deuda | 0.544 | 0.352 |
| IPC/CPI EE.UU. (nov-2026) | 2026-12-10T13:30:00Z | Dato macro | 0.404 | 0.266 |
| Decisión de tipos de interés del Banco de Canadá (BoC) | 2026-12-09T12:00:00Z | Política monetaria | 0.165 | 0.082 |
| CH SNB: Evaluación trimestral de política monetaria | 2026-12-10T12:00:00Z | Política monetaria | 0.115 | 0.057 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| La Fed cierra 2026 subiendo tipos y anticipa dos subidas más para 2027 | 2026-12-09 | anti | -0.304 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.294 |
| El yen cae a mínimo de 4 meses frente al dólar tras alza de la Fed | 2026-12-09 | anti | -0.257 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.216 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.206 |
| Trump exige recortes de tasas en correos a gobernadores de la Fed | 2026-12-09 | pro | +0.192 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.170 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.145 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-10T01:30:22Z",
 "onchain": {
  "scanned": [
   979488,
   979491
  ],
  "calls": 85,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 42,
  "eventos": 21,
  "urgentes": 20,
  "metodo": "gemini",
  "agregados": 18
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
