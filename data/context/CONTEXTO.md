# Contexto actual — CryptoAgent v4.2

Actualizado 2026-12-24T22:27:38Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: NEUTRAL** · sesgo +0.03 · riesgo de evento 0.15 · tamaño ×0.925 · compras permitidas

- Contexto neutral: sesgo +0.03, riesgo de evento 0.15

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| Vencimiento TRIMESTRAL de opciones BTC/ETH (Deribit) | 2026-12-25T08:00:00Z | Vencimiento de derivados | 0.175 | 0.128 |
| Vencimiento mensual de futuros de BTC en CME | 2026-12-25T16:00:00Z | Vencimiento de derivados | 0.05 | 0.026 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| Wall Street avanza tras extensión de la tregua comercial entre EE. UU. y China | 2026-12-24 | pro | +0.313 |
| Las acciones de EE. UU. extienden su avance ignorando datos negativos de inflaci | 2026-12-24 | pro | +0.257 |
| Medida de inflación favorita de la Fed sube a 3,8% superando la meta | 2026-12-24 | anti | -0.237 |
| Hong Kong exige a brokers cripto suspender retiros sin medidas de seguridad | 2026-12-21 | anti | -0.195 |
| Bitcoin cae por debajo de 46.000 dólares tras salidas de 902 millones de ETF | 2026-12-21 | anti | -0.174 |
| La Fed mantiene recargos de capital para grandes bancos sin cambios hasta 2027 | 2026-12-21 | pro | +0.132 |
| Circle planea abrir oficinas en Brasil para expandir sus stablecoins | 2026-12-14 | pro | +0.113 |
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.102 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-12-24T22:27:38Z",
 "onchain": {
  "scanned": [
   981473,
   981480
  ],
  "calls": 174,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 22,
  "eventos": 2,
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
