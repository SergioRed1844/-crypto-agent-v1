# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-04T03:15:23Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.14 · riesgo de evento 0.29 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Se gastaron 50.00 BTC P2PK de coinbase de 2009-2010 (bloque 30692); puede ser otro minero temprano, no Satoshi: bloquea 
- Stablecoins -4.48% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Empleo EE.UU./NFP (nov-2026) | 2026-12-04T13:30:00Z | Dato macro | 0.404 | 0.287 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.449 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.330 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.315 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.308 |
| Bitcoin cae con fuerza mientras las acciones de EE.UU. oscilan tras movimientos  | 2026-12-03 | anti | -0.221 |
| Trump aboga por bajar tasas tras dialogar con el presidente de la Fed | 2026-12-03 | pro | +0.214 |
| Drenan fondo de Dolomite vinculado a World Liberty tras caída de WLFI y desancla | 2026-12-02 | anti | -0.183 |
| Empresas en EE.UU. obtienen reembolsos millonarios por aranceles de Trump | 2026-12-01 | pro | +0.180 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-04T03:15:23Z",
 "onchain": {
  "scanned": [
   978694,
   978700
  ],
  "calls": 161,
  "stopped": null,
  "nuevas": 2
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 5,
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
