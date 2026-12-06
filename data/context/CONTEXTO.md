# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-06T11:27:02Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo +0.14 · riesgo de evento 0.02 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Se gastaron 50.00 BTC P2PK de coinbase de 2009-2010 (bloque 31883); puede ser otro minero temprano, no Satoshi: bloquea 
- Stablecoins -4.47% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| AU RBA: Decisión sobre la tasa de interés en efectivo | 2026-12-08T12:00:00Z | Política monetaria | 0.115 | 0.016 |
| Decisión de tipos de interés del Banco de Canadá (BoC) | 2026-12-09T12:00:00Z | Política monetaria | 0.165 | 0.008 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| EE. UU. pierde empleos inesperadamente en noviembre | 2026-12-06 | pro | +0.413 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.379 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.279 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.266 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.244 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.187 |
| Atención puesta en la decisión de tasas de la Fed tras sorpresiva pérdida de emp | 2026-12-05 | pro | +0.186 |
| ETFs spot de Bitcoin en EE. UU. registraron salidas netas de 716 millones de dól | 2026-12-03 | anti | -0.182 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-06T11:27:02Z",
 "onchain": {
  "scanned": [
   978999,
   979006
  ],
  "calls": 118,
  "stopped": null,
  "nuevas": 5
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 2,
  "eventos": 1,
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
