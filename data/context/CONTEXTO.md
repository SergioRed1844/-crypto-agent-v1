# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-04T15:05:14Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo +0.01 · riesgo de evento 0.00 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Se gastaron 50.00 BTC P2PK de coinbase de 2009-2010 (bloque 30692); puede ser otro minero temprano, no Satoshi: bloquea 
- Stablecoins -4.48% en 30 días (liquidez saliendo)

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.433 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.318 |
| El sector privado de EE.UU. añade 76.000 empleos en noviembre | 2026-12-04 | pro | +0.314 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.304 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.293 |
| ETFs spot de Bitcoin en EE. UU. registraron salidas netas de 716 millones de dól | 2026-12-03 | anti | -0.219 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.213 |
| Trump pide recortes de tipos a la Fed antes de su reunión | 2026-12-04 | pro | +0.208 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-04T15:05:14Z",
 "onchain": {
  "scanned": [
   978758,
   978759
  ],
  "calls": 69,
  "stopped": null,
  "nuevas": 1
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 13,
  "eventos": 5,
  "urgentes": 2,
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
