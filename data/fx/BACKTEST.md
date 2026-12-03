# Backtest del agente FX — Estrategia A (reacción intradía a datos macro)

Generado 2026-12-03T08:25:36.102327+00:00 · filas de eventos 33734 · huella `ecdd5bb86396`

Walk-forward: grupos (par, slot) activos por año de prueba → 2018: 0 · 2019: 0 · 2020: 0 · 2021: 0 · 2022: 0 · 2023: 0 · 2024: 0 · 2025: 0 · 2026: 0

## Veredicto: **sin ventaja neta — el agente no opera**

ningún (par, slot) pasó el umbral del EB en ningún año del walk-forward. Con costos reales ningún horario/par mostró un drift posterior creíble; el modelo
publicado tiene 0 grupos activos, así que el motor corre pero no abre posiciones.

## ¿Costo o señal? Mismo walk-forward con tres supuestos de costo

| supuesto | operaciones fuera de muestra | R medio fuera de muestra | grupos que el EB activó (año) |
|---|---|---|---|
| costos OANDA estimados (base) | 0 | — | — |
| solo spread real (cuenta ECN) | 0 | — | — |
| costo cero (límite teórico) | 0 | — | — |

## Diagnóstico con toda la muestra (dentro de muestra: explica, no valida)

| grupo | mejor variante | n días | R neto | t | R bruto mom 120 min | t bruto | costo (R) |
|---|---|---|---|---|---|---|---|
| EURUSD · UK_1200 | rev 60m z≥3 | 54 | -0.019 | -0.21 | +0.047 | 0.93 | 0.084 |
| EURUSD · US_0830 | rev 360m z≥3 | 167 | +0.016 | 0.26 | -0.015 | -0.36 | 0.049 |
| EURUSD · US_1000 | mom 60m z≥3 | 81 | +0.097 | 1.26 | +0.028 | 0.72 | 0.043 |
| EURUSD · US_1400 | rev 60m z≥3 | 111 | +0.035 | 0.46 | -0.022 | -0.54 | 0.069 |
| GBPUSD · UK_1200 | rev 60m z≥3 | 105 | -0.047 | -0.71 | -0.011 | -0.27 | 0.079 |
| GBPUSD · US_0830 | rev 120m z≥3 | 142 | +0.028 | 0.42 | -0.023 | -0.56 | 0.057 |
| GBPUSD · US_1000 | mom 60m z≥3 | 61 | +0.100 | 1.02 | +0.050 | 1.35 | 0.051 |
| GBPUSD · US_1400 | mom 120m z≥3 | 130 | -0.043 | -0.71 | +0.006 | 0.19 | 0.085 |
| USDCHF · US_0830 | rev 360m z≥3 | 171 | +0.045 | 0.80 | -0.018 | -0.44 | 0.094 |
| USDCHF · US_1000 | mom 360m z≥3 | 76 | +0.012 | 0.19 | +0.083 | 2.08 | 0.084 |
| USDCHF · US_1400 | rev 120m z≥3 | 134 | -0.056 | -0.84 | +0.013 | 0.35 | 0.137 |
| USDJPY · US_0830 | mom 360m z≥3 | 170 | -0.002 | -0.04 | +0.028 | 0.52 | 0.054 |
| USDJPY · US_1000 | mom 360m z≥3 | 127 | +0.042 | 0.82 | -0.025 | -0.71 | 0.043 |
| USDJPY · US_1400 | rev 120m z≥3 | 153 | -0.041 | -0.67 | -0.047 | -1.26 | 0.068 |
| USDMXN · MX_1300 | rev 360m z≥3 | 95 | -0.053 | -0.77 | -0.008 | -0.19 | 0.129 |
| USDMXN · US_0830 | rev 360m z≥3 | 114 | +0.012 | 0.18 | -0.061 | -1.41 | 0.104 |
| USDMXN · US_1000 | mom 120m z≥2 | 238 | -0.025 | -0.60 | +0.065 | 1.57 | 0.090 |
| USDMXN · US_1400 | rev 120m z≥3 | 150 | -0.087 | -1.53 | -0.010 | -0.29 | 0.128 |

Lectura: la mejor de 12 variantes por grupo con t < 2 es lo que se espera por azar entre ~200 ensayos; el R bruto muestra si había drift antes de costos.

## Modelo vigente (entrenado con todo hasta 2026-12-01)

Umbral P(ventaja>0) ajustado por variantes: 0.942. Solo se activan grupos que además operaron fuera de muestra con R medio > 0.

| grupo | dirección | horizonte | z mín | P(ventaja>0) | R medio a posteriori | n |
|---|---|---|---|---|---|---|
| — ningún grupo pasa: el agente no opera | | | | | | |
