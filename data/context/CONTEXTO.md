# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-22T00:26:34Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: NEUTRAL** · sesgo -0.20 · riesgo de evento 0.11 · tamaño ×0.945 · compras permitidas

- Contexto neutral: sesgo -0.20, riesgo de evento 0.11

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Ingreso y gasto personal / PCE EE.UU. (nov-2026) | 2026-12-23T13:30:00Z | Dato macro | 0.279 | 0.065 |
| PIB EE.UU. 3T-2026 (estimación tercera) | 2026-12-23T13:30:00Z | Dato macro | 0.204 | 0.047 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Hong Kong exige a brokers cripto suspender retiros sin medidas de seguridad | 2026-12-21 | anti | -0.241 |
| La Fed mantiene recargos de capital para grandes bancos sin cambios hasta 2027 | 2026-12-21 | pro | +0.236 |
| Bitcoin cae por debajo de 46.000 dólares tras salidas de 902 millones de ETF | 2026-12-21 | anti | -0.232 |
| Circle planea abrir oficinas en Brasil para expandir sus stablecoins | 2026-12-14 | pro | +0.152 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.125 |
| Bitcoin se debilita ante vientos en contra macroeconómicos y temores de segurida | 2026-12-15 | anti | -0.123 |
| Pérdida de paridad de USD1 pone a prueba reembolsos | 2026-12-01 | anti | -0.092 |
| Bitcoin cayó a 58k por pánico sobre IA rompiendo criptografía; Anthropic aclara  | 2026-12-01 | pro | +0.088 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-22T00:26:34Z",
 "onchain": {
  "scanned": [
   981109,
   981115
  ],
  "calls": 180,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 16,
  "eventos": 2,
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
