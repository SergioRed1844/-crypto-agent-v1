# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-03T23:18:44Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.08 · riesgo de evento 0.24 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 3,000 BTC con ≥5 años (0 con ≥10); el input más viejo tenía 7.8 años.
- Stablecoins -4.49% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Empleo EE.UU./NFP (nov-2026) | 2026-12-04T13:30:00Z | Dato macro | 0.404 | 0.243 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.454 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.333 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.318 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.313 |
| Trump aboga por bajar tasas tras dialogar con el presidente de la Fed | 2026-12-03 | pro | +0.222 |
| Drenan fondo de Dolomite vinculado a World Liberty tras caída de WLFI y desancla | 2026-12-02 | anti | -0.187 |
| Empresas en EE.UU. obtienen reembolsos millonarios por aranceles de Trump | 2026-12-01 | pro | +0.186 |
| Inversores retiran 1.930 millones de dólares de ETFs de Bitcoin y Ethereum en un | 2026-11-29 | anti | -0.157 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-03T23:18:44Z",
 "onchain": {
  "scanned": [
   978670,
   978671
  ],
  "calls": 97,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 12,
  "eventos": 4,
  "urgentes": 2,
  "metodo": "gemini",
  "agregados": 2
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
