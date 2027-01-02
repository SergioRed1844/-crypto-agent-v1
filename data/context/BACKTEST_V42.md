# Backtest de variantes v4.2 — ¿suman las capas nuevas?

Periodo 2021-01-01 → 2027-01-02 · pares BTCUSDT, ETHUSDT, SOLUSDT · comisión 0.10%/lado · slippage 0.05% · generado 2027-01-02T11:01:22Z. Sin LLM; el contexto usa pesos a priori y solo eventos con fecha anterior a la señal (sin look-ahead).

Fuera de muestra = entradas desde 2024-08-08 (mismo corte para todas las variantes).

| Variante | Señales | Trades | Ganadas | Expectativa R | PF | Máx DD R | Retorno % | IC95 R | Fuera de muestra: trades / exp. R / IC95 |
|---|---|---|---|---|---|---|---|---|---|
| A · v4.1 reglas actuales | 9199 | 416 | 0.341 | 0.122 | 1.18 | -21.14 | 12.23 | [-0.032, 0.274] | 169 / 0.042 / [-0.194, 0.274] |
| B · + ganancia neta | 9087 | 416 | 0.341 | 0.122 | 1.18 | -21.14 | 12.24 | [-0.032, 0.274] | 169 / 0.042 / [-0.194, 0.274] |
| C · + derivados (veto funding) | 8176 | 394 | 0.343 | 0.126 | 1.19 | -21.14 | 11.25 | [-0.028, 0.284] | 157 / 0.081 / [-0.168, 0.318] |
| C2 · + derivados estricto (F&G/funding) | 8176 | 394 | 0.343 | 0.126 | 1.19 | -21.14 | 11.25 | [-0.028, 0.284] | 157 / 0.081 / [-0.168, 0.318] |
| D · + contexto (calendario y eventos) | 9124 | 409 | 0.335 | 0.102 | 1.15 | -21.01 | 8.24 | [-0.052, 0.252] | 164 / -0.005 / [-0.23, 0.243] |
| D1 · + solo blackout de eventos programados | 9148 | 409 | 0.335 | 0.102 | 1.15 | -21.1 | 8.32 | [-0.052, 0.252] | 164 / -0.005 / [-0.23, 0.243] |
| D2 · + solo sesgo por eventos recientes | 9175 | 416 | 0.341 | 0.122 | 1.18 | -21.14 | 12.23 | [-0.032, 0.274] | 169 / 0.042 / [-0.194, 0.274] |
| E · + racha (pausa tras 5 pérdidas) | 9199 | 393 | 0.318 | 0.044 | 1.06 | -38.91 | 1.09 | [-0.107, 0.192] | 154 / -0.029 / [-0.27, 0.213] |
| F · v4.2 completo (B+C+D+E) | 7999 | 384 | 0.305 | -0.002 | 1.0 | -38.91 | -5.8 | [-0.153, 0.145] | 147 / -0.05 / [-0.298, 0.198] |
| G · ganancia neta + derivados estricto (sin contexto ni pausa) | 8066 | 394 | 0.343 | 0.126 | 1.19 | -21.14 | 11.25 | [-0.028, 0.284] | 157 / 0.081 / [-0.168, 0.318] |

## Rejilla del filtro de ganancia neta

| Umbral | Trades | Ganadas | Expectativa R | PF | IC95 R |
|---|---|---|---|---|---|
| neta≥0.0% y R:R neto≥0.0 | 416 | 0.341 | 0.122 | 1.18 | [-0.032, 0.274] |
| neta≥1.0% y R:R neto≥1.5 | 416 | 0.341 | 0.122 | 1.18 | [-0.032, 0.274] |
| neta≥1.5% y R:R neto≥1.8 | 416 | 0.341 | 0.122 | 1.18 | [-0.032, 0.274] |
| neta≥2.5% y R:R neto≥2.0 | 406 | 0.34 | 0.12 | 1.18 | [-0.036, 0.28] |
| neta≥4.0% y R:R neto≥2.0 | 406 | 0.34 | 0.12 | 1.18 | [-0.036, 0.28] |

Estados de contexto al momento de las señales: {'NEUTRAL': 8958, 'BLACKOUT': 51, 'RISK_ON': 160, 'CAUTION': 30}
Cobertura de datos: {'fear_greed_dias': 3254, 'funding': {'BTCUSDT': 7491, 'ETHUSDT': 7491, 'SOLUSDT': 6976}}

**Criterio:** Una capa SUMA si mejora la expectativa FUERA de muestra sin dejar < 30 trades, y el límite inferior del IC95 sube. Si solo mejora en muestra, es sobreajuste.
