# Contexto actual — CryptoAgent v4.2

Actualizado 2026-11-29T10:49:38Z UTC. Se recalcula cada hora; el calendario y los pesos cada 15 días.

**Estado: RISK_OFF** · sesgo -0.45 · riesgo de evento 0.24 · tamaño ×0.0 · VETO a compras

- Alerta on-chain alta: Ballena dormida movió 7,281 BTC con ≥5 años (0 con ≥10); el input más viejo tenía 7.1 años.
- Stablecoins -5.53% en 30 días (liquidez saliendo)

| Próximo evento | UTC | Categoría | Magnitud | Riesgo |
|---|---|---|---|---|
| España: elecciones generales anticipadas (convocadas por Sánchez el 5-oct-2026) | 2026-11-29T12:00:00Z | Elección | 0.235 | 0.235 |
| AI Act (tras el Digital Omnibus, vigente desde 27-jul-2026): termina la gracia d | 2026-12-02T12:00:00Z | Regulación tecnología / IA | 0.13 | 0.01 |

| Evento reciente | Fecha | Postura | Aporte al sesgo |
|---|---|---|---|
| FDIC cierra banco de 6.000 millones en Indiana, la mayor quiebra bancaria en dos | 2026-11-28 | pro | +0.627 |
| CZ reconoce complacencia en Binance tras hackeo de 6.300 millones de dólares | 2026-11-28 | anti | -0.325 |
| Turbulencia en Nvidia aumenta temores de Wall Street sobre el boom de la IA | 2026-11-25 | anti | -0.317 |
| El ETF de Bitcoin de BlackRock pierde 2.800 millones de dólares en 8 sesiones | 2026-11-28 | anti | -0.223 |
| Trump propone tope del 10% a tasas de tarjetas de crédito | 2026-11-28 | pro | +0.219 |
| Inflación subyacente de Tokio sube al 2,9% en noviembre | 2026-11-28 | anti | -0.212 |
| El Departamento de Justicia busca recuperar 1.100 millones robados a Binance por | 2026-11-24 | pro | +0.211 |
| Probabilidad implícita de subida de tipos de la Fed en diciembre alcanza el 95% | 2026-11-29 | anti | -0.209 |

Calendario completo: [CALENDARIO.md](CALENDARIO.md) · Pesos: [EVENTOS.md](EVENTOS.md) · Datos: `context_signal.json`, `calendar.json`, `weights.json`, `alerts_onchain.json`

<details><summary>Reporte de la última corrida</summary>

```json
{
 "modo": "watch",
 "inicio": "2026-11-29T10:49:38Z",
 "onchain": {
  "scanned": [
   978054,
   978061
  ],
  "calls": 41,
  "stopped": null,
  "nuevas": 0
 },
 "noticias": {
  "cryptopanic": "sin CRYPTOPANIC_API_KEY",
  "titulares": 10,
  "eventos": 2,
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
