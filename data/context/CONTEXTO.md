# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-03T06:32:26Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.22 · riesgo de evento 0.12 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 1,500 BTC con ≥5 años (0 con ≥10); el input más viejo tenía 6.3 años.
- Stablecoins -4.49% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Empleo EE.UU./NFP (nov-2026) | 2026-12-04T13:30:00Z | Dato macro | 0.404 | 0.121 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.477 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.350 |
| Fireblocks solicita aprobación de la OCC para convertirse en banco fiduciario na | 2026-12-01 | pro | +0.336 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.335 |
| Empresas en EE.UU. obtienen reembolsos millonarios por aranceles de Trump | 2026-12-01 | pro | +0.214 |
| Drenan fondo de Dolomite vinculado a World Liberty tras caída de WLFI y desancla | 2026-12-02 | anti | -0.207 |
| Inversores retiran 1.930 millones de dólares de ETFs de Bitcoin y Ethereum en un | 2026-11-29 | anti | -0.168 |
| Criptógrafos forman nuevo grupo ante temores de que la IA quiebre la encriptació | 2026-11-30 | anti | -0.159 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-03T06:32:26Z",
 "onchain": {
  "scanned": [
   978581,
   978588
  ],
  "calls": 198,
  "stopped": null,
  "nuevas": 4
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 10,
  "eventos": 1,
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
