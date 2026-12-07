# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-07T12:05:59Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo +0.10 · riesgo de evento 0.15 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Se gastaron 50.00 BTC P2PK de coinbase de 2009-2010 (bloque 31749); puede ser otro minero temprano, no Satoshi: bloquea 
- Stablecoins -4.0% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Decisión FOMC (8-9 dic) + SEP/dot plot; conferencia de Warsh 14:30 | 2026-12-09T19:00:00Z | Política monetaria | 0.615 | 0.08 |
| AU RBA: Decisión sobre la tasa de interés en efectivo | 2026-12-08T12:00:00Z | Política monetaria | 0.115 | 0.045 |
| Decisión de tipos de interés del Banco de Canadá (BoC) | 2026-12-09T12:00:00Z | Política monetaria | 0.165 | 0.024 |
| CH SNB: Evaluación trimestral de política monetaria | 2026-12-10T12:00:00Z | Política monetaria | 0.115 | 0.006 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.353 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.259 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.247 |
| EE. UU. pierde empleos inesperadamente en noviembre | 2026-12-06 | pro | +0.247 |
| Trump exige recortes de tasas a la Reserva Federal | 2026-12-07 | pro | +0.224 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.220 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.174 |
| ETFs spot de Bitcoin en EE. UU. registraron salidas netas de 716 millones de dól | 2026-12-03 | anti | -0.164 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-07T12:05:59Z",
 "onchain": {
  "scanned": [
   979153,
   979155
  ],
  "calls": 107,
  "stopped": null,
  "nuevas": 2
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 15,
  "eventos": 4,
  "urgentes": 1,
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
