# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-06T13:25:18Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo +0.13 · riesgo de evento 0.03 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Se gastaron 50.00 BTC P2PK de coinbase de 2009-2010 (bloque 33007); puede ser otro minero temprano, no Satoshi: bloquea 
- Stablecoins -4.47% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| AU RBA: Decisión sobre la tasa de interés en efectivo | 2026-12-08T12:00:00Z | Política monetaria | 0.115 | 0.017 |
| Decisión de tipos de interés del Banco de Canadá (BoC) | 2026-12-09T12:00:00Z | Política monetaria | 0.165 | 0.009 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| EE. UU. pierde empleos inesperadamente en noviembre | 2026-12-06 | pro | +0.397 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.377 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.277 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.265 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.242 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.186 |
| Atención puesta en la decisión de tasas de la Fed tras sorpresiva pérdida de emp | 2026-12-05 | pro | +0.183 |
| ETFs spot de Bitcoin en EE. UU. registraron salidas netas de 716 millones de dól | 2026-12-03 | anti | -0.181 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-06T13:25:18Z",
 "onchain": {
  "scanned": [
   979010,
   979015
  ],
  "calls": 145,
  "stopped": null,
  "nuevas": 2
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
