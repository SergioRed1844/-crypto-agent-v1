# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-10T00:31:15Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.07 · riesgo de evento 0.57 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 2,525 BTC con ≥5 años (2,525 con ≥10); el input más viejo tenía 15.1 años.
- Stablecoins -3.36% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Vence la resolución continua (CR) FY2027: riesgo de cierre de gobierno | 2026-12-11T12:00:00Z | Fiscal / deuda | 0.544 | 0.338 |
| IPC/CPI EE.UU. (nov-2026) | 2026-12-10T13:30:00Z | Dato macro | 0.404 | 0.256 |
| Decisión de tipos de interés del Banco de Canadá (BoC) | 2026-12-09T12:00:00Z | Política monetaria | 0.165 | 0.082 |
| CH SNB: Evaluación trimestral de política monetaria | 2026-12-10T12:00:00Z | Política monetaria | 0.115 | 0.057 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.295 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.216 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.207 |
| Trump exige recortes de tasas en correos a gobernadores de la Fed | 2026-12-09 | pro | +0.194 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.171 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.145 |
| ETFs spot de Bitcoin en EE. UU. registraron salidas netas de 716 millones de dól | 2026-12-03 | anti | -0.128 |
| Se anticipa alza de tasas de la Fed mientras sube Wall Street | 2026-12-09 | anti | -0.121 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-10T00:31:15Z",
 "onchain": {
  "scanned": [
   979480,
   979487
  ],
  "calls": 148,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 0,
  "eventos": 0,
  "urgentes": 0,
  "metodo": "gemini",
  "agregados": 0
 },
 "gemini": {
  "model": null,
  "ok": 0,
  "errors": []
 },
 "macro_fuentes_ok": 2
}
```
</details>
