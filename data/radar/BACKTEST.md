# Radar EB — validación fuera de muestra

Entrenamiento: disparos **antes de 2022-01-01** · Prueba: **desde 2022-01-01**. Especificaciones probadas (setup × clase × horizonte): **48** — con tantas pruebas, algún resultado bueno puede ser azar (C11-009 B). Umbrales fijados el 18-oct-2026 antes de ver datos.

τ entre setups (logit, entrenamiento): 0.139

## 1. ¿El encogimiento EB predice mejor? (Brier, menor es mejor)

| Clase | Horizonte | Filas | Episodios | Acierto real | Brier EB | Brier tasa base | Brier crudo activo | Brier crudo setup | Skill vs base | Día cualquiera (prueba) |
|---|---|---|---|---|---|---|---|---|---|---|
| bmv | 7 d | 502 | 115 | 31.3% | 0.2150 | 0.2141 | 0.2179 | 0.2192 | -0.4% | 27.2% |
| bmv | 30 d | 492 | 46 | 41.7% | 0.2496 | 0.2511 | 0.2501 | 0.2401 | +0.6% | 33.3% |
| bmv | 90 d | 482 | 44 | 41.3% | 0.2448 | 0.2448 | 0.2574 | 0.2471 | +0.0% | 38.5% |
| crypto | 7 d | 314 | 72 | 27.7% | 0.2388 | 0.2375 | 0.2834 | 0.2705 | -0.5% | 37.5% |
| crypto | 30 d | 294 | 33 | 24.8% | 0.2523 | 0.2555 | 0.2767 | 0.2370 | +1.2% | 38.4% |
| crypto | 90 d | 289 | 31 | 33.2% | 0.3048 | 0.3084 | 0.3096 | 0.2676 | +1.2% | 39.7% |
| us | 7 d | 574 | 106 | 39.0% | 0.2407 | 0.2453 | 0.2436 | 0.2399 | +1.9% | 30.8% |
| us | 30 d | 546 | 45 | 44.7% | 0.2606 | 0.2633 | 0.2564 | 0.2469 | +1.0% | 37.5% |
| us | 90 d | 535 | 43 | 52.5% | 0.2590 | 0.2606 | 0.2595 | 0.2454 | +0.6% | 44.3% |

Skill > 0: el modelo le gana a 'la tasa base del activo' fuera de muestra. Si EB < crudo, el encogimiento sirvió (la promesa de James-Stein).

## 2. Calibración (todas las filas de prueba)

| Tramo predicho | n | Predicho | Real |
|---|---|---|---|
| 0%–40% | 1844 | 32.6% | 39.3% |
| 40%–50% | 1396 | 44.5% | 40.8% |
| 50%–60% | 674 | 54.2% | 33.8% |
| 60%–70% | 59 | 65.2% | 33.9% |
| 70%–100% | 55 | 81.0% | 43.6% |

## 3. Setups fuera de muestra vs comprar un día cualquiera

| Setup | Clase | Horizonte | Disparos | Episodios | Acierto | Base local (predicción) | Día cualquiera real (prueba) | Predicho EB | Neto medio | Neto día cualquiera (prueba) |
|---|---|---|---|---|---|---|---|---|---|---|
| PANICO_SIN_DANO | bmv | 7 d | 15 | 4 | 40.0% | 26.6% | 27.1% | 28.6% | 1.4% | -0.3% |
| PANICO_SIN_DANO | bmv | 30 d | 15 | 3 | 73.3% | 34.1% | 32.7% | 35.8% | 7.5% | 0.6% |
| PANICO_SIN_DANO | bmv | 90 d | 15 | 3 | 40.0% | 43.1% | 38.2% | 43.3% | 4.6% | 2.5% |
| PANICO_SIN_DANO | crypto | 7 d | 86 | 12 | 20.9% | 47.0% | 37.5% | 47.6% | -7.3% | -0.1% |
| PANICO_SIN_DANO | crypto | 30 d | 75 | 9 | 24.0% | 50.8% | 38.9% | 49.5% | -7.3% | 1.2% |
| PANICO_SIN_DANO | crypto | 90 d | 75 | 9 | 40.0% | 60.7% | 40.9% | 60.0% | -1.7% | 5.7% |
| PANICO_SIN_DANO | us | 7 d | 121 | 18 | 47.9% | 28.3% | 30.0% | 33.1% | 1.3% | 0.1% |
| PANICO_SIN_DANO | us | 30 d | 102 | 14 | 50.0% | 35.6% | 36.7% | 40.1% | 2.6% | 1.1% |
| PANICO_SIN_DANO | us | 90 d | 102 | 14 | 53.9% | 43.1% | 43.8% | 45.7% | 7.6% | 4.2% |
| CAPITULACION | bmv | 7 d | 14 | 10 | 28.6% | 25.3% | 28.2% | 27.4% | -0.1% | -0.5% |
| CAPITULACION | bmv | 30 d | 14 | 7 | 28.6% | 33.5% | 34.3% | 35.2% | -1.7% | -0.0% |
| CAPITULACION | bmv | 90 d | 14 | 7 | 35.7% | 43.2% | 36.4% | 45.5% | 2.2% | 0.7% |
| CAPITULACION | crypto | 7 d | 67 | 13 | 19.4% | 47.4% | 37.4% | 47.7% | -6.5% | -0.2% |
| CAPITULACION | crypto | 30 d | 58 | 10 | 13.8% | 50.8% | 37.7% | 50.6% | -10.8% | 0.9% |
| CAPITULACION | crypto | 90 d | 58 | 10 | 27.6% | 62.4% | 38.2% | 62.2% | -6.2% | 5.0% |
| CAPITULACION | us | 7 d | 42 | 16 | 45.2% | 31.3% | 33.2% | 35.8% | 1.9% | 0.1% |
| CAPITULACION | us | 30 d | 38 | 8 | 55.3% | 37.7% | 39.1% | 40.4% | 4.3% | 1.4% |
| CAPITULACION | us | 90 d | 38 | 8 | 73.7% | 45.8% | 45.5% | 47.1% | 13.7% | 5.2% |
| CHOQUE_POLITICO | bmv | 7 d | 33 | 4 | 33.3% | 25.9% | 26.2% | 26.1% | 0.3% | -0.4% |
| CHOQUE_POLITICO | bmv | 30 d | 33 | 4 | 57.6% | 34.4% | 32.2% | 35.2% | 5.2% | 0.5% |
| CHOQUE_POLITICO | bmv | 90 d | 33 | 4 | 51.5% | 43.3% | 37.4% | 43.6% | 7.8% | 2.3% |
| CHOQUE_POLITICO | crypto | 7 d | 26 | 3 | 7.7% | 46.9% | 37.5% | 47.1% | -6.2% | -0.1% |
| CHOQUE_POLITICO | crypto | 30 d | 26 | 3 | 11.5% | 51.0% | 38.6% | 51.2% | -6.7% | 1.2% |
| CHOQUE_POLITICO | crypto | 90 d | 26 | 3 | 7.7% | 61.2% | 40.1% | 61.3% | -13.8% | 5.7% |
| CHOQUE_POLITICO | us | 7 d | 66 | 5 | 27.3% | 30.0% | 31.5% | 30.3% | 0.0% | 0.1% |
| CHOQUE_POLITICO | us | 30 d | 66 | 4 | 63.6% | 37.3% | 38.0% | 37.5% | 5.2% | 1.3% |
| CHOQUE_POLITICO | us | 90 d | 66 | 4 | 66.7% | 44.8% | 45.0% | 45.3% | 12.4% | 4.7% |
| MIEDO_HOGARES | bmv | 7 d | 1 | 1 | 100.0% | 15.7% | 16.1% | 15.7% | 4.0% | -0.5% |
| MIEDO_HOGARES | bmv | 30 d | 1 | 1 | 100.0% | 26.3% | 23.4% | 26.2% | 13.2% | 0.2% |
| MIEDO_HOGARES | bmv | 90 d | 1 | 1 | 100.0% | 34.5% | 31.7% | 34.5% | 14.1% | 1.7% |
| MIEDO_HOGARES | us | 7 d | 98 | 7 | 43.9% | 24.1% | 26.4% | 24.3% | 1.8% | 0.0% |
| MIEDO_HOGARES | us | 30 d | 98 | 6 | 43.9% | 31.2% | 33.7% | 31.4% | 2.5% | 0.9% |
| MIEDO_HOGARES | us | 90 d | 98 | 6 | 52.0% | 39.0% | 40.7% | 39.2% | 6.3% | 3.4% |
| CHOQUE_PESO | bmv | 7 d | 160 | 27 | 33.8% | 27.4% | 28.1% | 29.2% | -0.1% | -0.4% |
| CHOQUE_PESO | bmv | 30 d | 151 | 20 | 46.4% | 35.8% | 33.8% | 37.8% | 2.8% | 0.4% |
| CHOQUE_PESO | bmv | 90 d | 144 | 19 | 41.7% | 44.3% | 38.2% | 45.1% | 3.7% | 2.1% |
| ATENCION_MOMENTUM | crypto | 7 d | 51 | 25 | 27.5% | 46.7% | 37.6% | 46.4% | -0.6% | -0.0% |
| ATENCION_MOMENTUM | crypto | 30 d | 51 | 15 | 39.2% | 50.5% | 38.6% | 49.9% | 4.1% | 1.5% |
| ATENCION_MOMENTUM | crypto | 90 d | 51 | 15 | 49.0% | 60.2% | 41.0% | 59.1% | 19.8% | 7.0% |
| PULLBACK_TENDENCIA | bmv | 7 d | 279 | 106 | 29.0% | 29.2% | 29.1% | 34.5% | -0.1% | -0.3% |
| PULLBACK_TENDENCIA | bmv | 30 d | 278 | 45 | 36.0% | 37.5% | 35.1% | 38.1% | 1.0% | 0.7% |
| PULLBACK_TENDENCIA | bmv | 90 d | 275 | 43 | 40.0% | 46.0% | 40.7% | 45.8% | 2.8% | 2.8% |
| PULLBACK_TENDENCIA | crypto | 7 d | 84 | 35 | 47.6% | 47.8% | 37.5% | 48.2% | 1.5% | -0.1% |
| PULLBACK_TENDENCIA | crypto | 30 d | 84 | 21 | 28.6% | 51.4% | 37.7% | 50.6% | -2.6% | 1.1% |
| PULLBACK_TENDENCIA | crypto | 90 d | 79 | 19 | 29.1% | 63.3% | 38.0% | 62.1% | -3.4% | 6.1% |
| PULLBACK_TENDENCIA | us | 7 d | 247 | 102 | 34.8% | 31.8% | 33.4% | 35.5% | 0.2% | 0.1% |
| PULLBACK_TENDENCIA | us | 30 d | 242 | 44 | 36.0% | 38.6% | 39.3% | 39.6% | 0.8% | 1.5% |
| PULLBACK_TENDENCIA | us | 90 d | 231 | 42 | 44.6% | 44.7% | 46.3% | 46.3% | 5.5% | 5.6% |

## 4. Reglas de alerta en el periodo de prueba

Regla activa: **relativo**. Sin contexto v4.2 ni verificación de noticias ni tope semanal (no existen hacia atrás): en vivo hay más filtros, no menos. Se reportan las tres reglas para que se vea el costo de cada una.

| Regla | Alertas | Episodios | Por año | Acierto | Día cualquiera (local) | Predicho | Neto medio | Mediana | Neto día cualquiera | % positivas | Peor caída |
|---|---|---|---|---|---|---|---|---|---|---|---|
| relativo | 18 | 11 | 3.7 | 55.6% | 31.3% | 37.2% | 2.0% | 2.6% | 0.5% | 61% | -21.8% |
| estricta | 0 | 0 | 0.0 | — | — | — | — | — | — | — | — |
| selectivo | 0 | 0 | 0.0 | — | — | — | — | — | — | — | — |

Alertas de la regla activa (relativo):

| Fecha | Activo | Setup | Horizonte | P | Base | Ganó | Neto | Peor caída |
|---|---|---|---|---|---|---|---|---|
| 2022-03-07 | DIA | PANICO_SIN_DANO | 30 d | 32% | 25% | sí | 5.5% | -0.7% |
| 2022-04-22 | DIA | PANICO_SIN_DANO | 30 d | 31% | 25% | no | -5.2% | -8.8% |
| 2022-04-22 | XLV | PANICO_SIN_DANO | 30 d | 35% | 28% | no | -2.0% | -6.0% |
| 2022-04-27 | NVDA | CAPITULACION | 7 d | 47% | 42% | sí | 7.0% | -3.0% |
| 2022-04-29 | XLP | PANICO_SIN_DANO | 30 d | 27% | 20% | no | -5.0% | -11.0% |
| 2022-09-01 | NVDA | CAPITULACION | 7 d | 45% | 40% | sí | 1.9% | -5.3% |
| 2022-10-07 | TSLA | CAPITULACION | 7 d | 48% | 42% | no | -8.7% | -8.8% |
| 2022-11-21 | TSLA | CAPITULACION | 7 d | 46% | 41% | sí | 7.0% | -1.5% |
| 2024-12-18 | DIA | PANICO_SIN_DANO | 30 d | 32% | 26% | sí | 3.4% | -1.8% |
| 2024-12-18 | XLP | PANICO_SIN_DANO | 30 d | 27% | 20% | no | -3.1% | -4.7% |
| 2025-03-10 | DIA | PANICO_SIN_DANO | 30 d | 33% | 27% | no | -10.1% | -12.3% |
| 2025-03-10 | TSLA | CAPITULACION | 7 d | 48% | 43% | sí | 5.4% | -3.7% |
| 2025-04-03 | DIA | PANICO_SIN_DANO | 30 d | 33% | 27% | sí | 4.2% | -7.2% |
| 2025-04-04 | NVDA | CAPITULACION | 7 d | 47% | 42% | sí | 26.6% | -1.0% |
| 2025-04-04 | XLP | PANICO_SIN_DANO | 30 d | 27% | 21% | sí | 6.0% | -1.3% |
| 2025-04-04 | XLV | PANICO_SIN_DANO | 30 d | 33% | 27% | no | 1.8% | -1.6% |
| 2025-10-10 | DIA | PANICO_SIN_DANO | 30 d | 34% | 28% | sí | 3.2% | -0.8% |
| 2026-11-17 | NVDA | CAPITULACION | 7 d | 45% | 40% | no | -2.6% | -21.8% |

## 5. Mejor día de compra

### Ventana de entrada después del disparador
| Setup | Clase | Horizonte | Encogido entrenamiento (t+1,2,3,5,8) | P(mejor) | Crudo prueba |
|---|---|---|---|---|---|
| ATENCION_MOMENTUM | crypto | 7 d | 45% · 45% · 45% · 45% · 45% | 19% · 20% · 20% · 23% · 19% | 27% · 31% · 27% · 37% · 39% |
| ATENCION_MOMENTUM | crypto | 30 d | 34% · 34% · 34% · 34% · 34% | 19% · 20% · 20% · 22% · 19% | 39% · 37% · 33% · 37% · 39% |
| ATENCION_MOMENTUM | crypto | 90 d | 38% · 38% · 38% · 38% · 38% | 19% · 20% · 20% · 22% · 19% | 49% · 49% · 49% · 53% · 47% |
| CAPITULACION | bmv | 7 d | 36% · 36% · 36% · 36% · 36% | 19% · 20% · 20% · 22% · 19% | 29% · 21% · 29% · 50% · 21% |
| CAPITULACION | bmv | 30 d | 52% · 52% · 52% · 52% · 52% | 19% · 20% · 20% · 22% · 19% | 29% · 29% · 21% · 21% · 29% |
| CAPITULACION | bmv | 90 d | 59% · 59% · 59% · 59% · 59% | 20% · 20% · 20% · 22% · 18% | 36% · 29% · 36% · 21% · 29% |
| CAPITULACION | crypto | 7 d | 51% · 51% · 51% · 51% · 51% | 19% · 20% · 20% · 23% · 19% | 19% · 27% · 34% · 40% · 54% |
| CAPITULACION | crypto | 30 d | 40% · 40% · 40% · 40% · 40% | 19% · 20% · 20% · 22% · 19% | 14% · 21% · 28% · 22% · 34% |
| CAPITULACION | crypto | 90 d | 44% · 44% · 44% · 44% · 44% | 19% · 20% · 20% · 23% · 19% | 28% · 31% · 34% · 38% · 43% |
| CAPITULACION | us | 7 d | 48% · 46% · 41% · 40% · 45% | 48% · 27% · 3% · 2% · 20% | 45% · 52% · 52% · 37% · 28% |
| CAPITULACION | us | 30 d | 51% · 51% · 51% · 51% · 51% | 20% · 20% · 19% · 22% · 19% | 55% · 50% · 53% · 58% · 53% |
| CAPITULACION | us | 90 d | 56% · 56% · 56% · 56% · 56% | 20% · 20% · 19% · 22% · 19% | 74% · 68% · 66% · 68% · 58% |
| CHOQUE_PESO | bmv | 7 d | 32% · 32% · 32% · 32% · 32% | 20% · 19% · 20% · 22% · 18% | 34% · 24% · 38% · 33% · 36% |
| CHOQUE_PESO | bmv | 30 d | 44% · 44% · 44% · 44% · 44% | 19% · 20% · 20% · 23% · 19% | 46% · 47% · 48% · 43% · 45% |
| CHOQUE_PESO | bmv | 90 d | 49% · 49% · 49% · 49% · 49% | 19% · 20% · 20% · 23% · 19% | 42% · 44% · 49% · 41% · 40% |
| PANICO_SIN_DANO | bmv | 7 d | 34% · 34% · 34% · 34% · 34% | 19% · 20% · 20% · 22% · 19% | 40% · 53% · 87% · 53% · 73% |
| PANICO_SIN_DANO | bmv | 30 d | 40% · 40% · 40% · 40% · 40% | 20% · 20% · 19% · 22% · 19% | 73% · 67% · 73% · 53% · 67% |
| PANICO_SIN_DANO | bmv | 90 d | 44% · 44% · 44% · 44% · 44% | 19% · 20% · 19% · 23% · 19% | 40% · 40% · 47% · 40% · 40% |
| PANICO_SIN_DANO | crypto | 7 d | 48% · 48% · 48% · 48% · 48% | 19% · 20% · 19% · 23% · 19% | 21% · 20% · 20% · 31% · 62% |
| PANICO_SIN_DANO | crypto | 30 d | 24% · 24% · 24% · 24% · 24% | 19% · 19% · 20% · 22% · 19% | 24% · 20% · 20% · 35% · 33% |
| PANICO_SIN_DANO | crypto | 90 d | 39% · 39% · 39% · 39% · 39% | 19% · 20% · 19% · 22% · 19% | 40% · 37% · 37% · 41% · 55% |
| PANICO_SIN_DANO | us | 7 d | 36% · 36% · 36% · 36% · 36% | 19% · 20% · 19% · 23% · 18% | 48% · 58% · 40% · 34% · 43% |
| PANICO_SIN_DANO | us | 30 d | 41% · 41% · 41% · 41% · 41% | 19% · 20% · 19% · 23% · 19% | 50% · 61% · 51% · 38% · 41% |
| PANICO_SIN_DANO | us | 90 d | 48% · 48% · 48% · 48% · 48% | 19% · 20% · 19% · 23% · 19% | 54% · 58% · 56% · 54% · 56% |
| PULLBACK_TENDENCIA | bmv | 7 d | 36% · 33% · 32% · 29% · 26% | 79% · 15% · 5% · 0% · 0% | 29% · 27% · 30% · 28% · 30% |
| PULLBACK_TENDENCIA | bmv | 30 d | 37% · 37% · 37% · 37% · 37% | 20% · 20% · 19% · 22% · 19% | 36% · 36% · 41% · 35% · 33% |
| PULLBACK_TENDENCIA | bmv | 90 d | 46% · 46% · 46% · 46% · 46% | 19% · 20% · 19% · 23% · 19% | 40% · 37% · 40% · 41% · 38% |
| PULLBACK_TENDENCIA | crypto | 7 d | 43% · 43% · 43% · 43% · 43% | 20% · 19% · 19% · 23% · 19% | 48% · 40% · 39% · 37% · 30% |
| PULLBACK_TENDENCIA | crypto | 30 d | 41% · 41% · 41% · 41% · 41% | 19% · 20% · 19% · 23% · 19% | 29% · 25% · 25% · 31% · 26% |
| PULLBACK_TENDENCIA | crypto | 90 d | 50% · 50% · 50% · 50% · 50% | 19% · 20% · 19% · 23% · 19% | 29% · 25% · 24% · 23% · 24% |
| PULLBACK_TENDENCIA | us | 7 d | 37% · 37% · 36% · 36% · 36% | 21% · 20% · 19% · 21% · 19% | 35% · 34% · 36% · 32% · 32% |
| PULLBACK_TENDENCIA | us | 30 d | 42% · 42% · 42% · 42% · 42% | 19% · 20% · 19% · 23% · 19% | 36% · 37% · 38% · 38% · 34% |
| PULLBACK_TENDENCIA | us | 90 d | 47% · 47% · 47% · 47% · 47% | 20% · 20% · 19% · 22% · 19% | 45% · 45% · 42% · 43% · 45% |

### Día de la semana (comprar un día cualquiera, 7 días)

| Clase | Días | Encogido entrenamiento | P(mejor) | Crudo prueba |
|---|---|---|---|---|
| crypto | lunes · martes · miércoles · jueves · viernes · sábado · domingo | 44.4% · 44.4% · 44.4% · 44.4% · 44.4% · 44.4% · 44.4% | 15% · 14% · 14% · 16% · 14% · 13% · 16% | 36.9% · 37.4% · 38.5% · 38.0% · 38.5% · 37.0% · 36.4% |
| us | lunes · martes · miércoles · jueves · viernes | 28.0% · 28.0% · 27.9% · 27.9% · 28.0% | 20% · 20% · 19% · 21% · 20% | 30.0% · 30.7% · 30.7% · 31.2% · 31.1% |
| bmv | lunes · martes · miércoles · jueves · viernes | 26.1% · 26.1% · 26.1% · 26.1% · 26.1% | 20% · 21% · 19% · 21% · 20% | 26.7% · 27.9% · 27.7% · 27.0% · 26.6% |

Escepticismo de calendario: peso de evidencia 0.16 (E5 × 0.4 por publicación antigua, C08-008/C11-006) → concentración mínima del prior 2000·(1−w).

## Fuentes

| Serie | OK | Último dato | Nota |
|---|---|---|---|
| AAPL | sí | 2026-12-03 | caché yahoo |
| AC.MX | sí | 2026-12-03 | caché yahoo |
| ADA | sí | 2026-12-04 | caché binance |
| ALSEA.MX | sí | 2026-12-03 | caché yahoo |
| AMXB.MX | sí | 2026-12-03 | caché yahoo |
| AMZN | sí | 2026-12-03 | caché yahoo |
| ASURB.MX | sí | 2026-12-03 | caché yahoo |
| AVAX | sí | 2026-12-04 | caché binance |
| BBAJIOO.MX | sí | 2026-12-03 | caché yahoo |
| BCH | sí | 2026-12-04 | caché binance |
| BIMBOA.MX | sí | 2026-12-03 | caché yahoo |
| BTC | sí | 2026-12-04 | caché binance |
| CEMEXCPO.MX | sí | 2026-12-03 | caché yahoo |
| DIA | sí | 2026-12-03 | caché yahoo |
| DOGE | sí | 2026-12-04 | caché binance |
| DOT | sí | 2026-12-04 | caché binance |
| ETH | sí | 2026-12-04 | caché binance |
| FEMSAUBD.MX | sí | 2026-12-03 | caché yahoo |
| GAPB.MX | sí | 2026-12-03 | caché yahoo |
| GFNORTEO.MX | sí | 2026-12-03 | caché yahoo |
| GLD | sí | 2026-12-03 | caché yahoo |
| GMEXICOB.MX | sí | 2026-12-03 | caché yahoo |
| GOOGL | sí | 2026-12-03 | caché yahoo |
| GRUMAB.MX | sí | 2026-12-03 | caché yahoo |
| IWM | sí | 2026-12-03 | caché yahoo |
| JPM | sí | 2026-12-03 | caché yahoo |
| KIMBERA.MX | sí | 2026-12-03 | caché yahoo |
| KOFUBL.MX | sí | 2026-12-03 | caché yahoo |
| LINK | sí | 2026-12-04 | caché binance |
| LIVEPOLC-1.MX | sí | 2026-12-03 | caché yahoo |
| LTC | sí | 2026-12-04 | caché binance |
| META | sí | 2026-12-03 | caché yahoo |
| MSFT | sí | 2026-12-03 | caché yahoo |
| MXN=X | sí | 2026-12-04 | caché yahoo |
| NAFTRACISHRS.MX | sí | 2026-12-03 | caché yahoo |
| NVDA | sí | 2026-12-03 | caché yahoo |
| OMAB.MX | sí | 2026-12-03 | caché yahoo |
| ORBIA.MX | sí | 2026-12-03 | caché yahoo |
| PINFRA.MX | sí | 2026-12-03 | caché yahoo |
| QQQ | sí | 2026-12-03 | caché yahoo |
| SMH | sí | 2026-12-03 | caché yahoo |
| SOL | sí | 2026-12-04 | caché binance |
| SPY | sí | 2026-12-03 | caché yahoo |
| TRX | sí | 2026-12-04 | caché binance |
| TSLA | sí | 2026-12-03 | caché yahoo |
| WALMEX.MX | sí | 2026-12-03 | caché yahoo |
| WMT | sí | 2026-12-03 | caché yahoo |
| XLE | sí | 2026-12-03 | caché yahoo |
| XLF | sí | 2026-12-03 | caché yahoo |
| XLI | sí | 2026-12-03 | caché yahoo |
| XLK | sí | 2026-12-03 | caché yahoo |
| XLP | sí | 2026-12-03 | caché yahoo |
| XLU | sí | 2026-12-03 | caché yahoo |
| XLV | sí | 2026-12-03 | caché yahoo |
| XLY | sí | 2026-12-03 | caché yahoo |
| XOM | sí | 2026-12-03 | caché yahoo |
| XRP | sí | 2026-12-04 | caché binance |
| ^MXX | sí | 2026-12-03 | caché yahoo |
| ^VIX | sí | 2026-12-03 | caché yahoo |
| contexto_v42 | sí | 2026-12-04T05:13:35Z | RISK_OFF |
| fear_greed | sí | 2026-12-04 | alternative.me |
| wiki_en_Bankruptcy | sí | 2026-12-03 | wikimedia |
| wiki_en_Bitcoin | sí | 2026-12-03 | wikimedia |
| wiki_en_Cryptocurrency | sí | 2026-12-03 | wikimedia |
| wiki_en_Dogecoin | sí | 2026-12-03 | wikimedia |
| wiki_en_Ethereum | sí | 2026-12-03 | wikimedia |
| wiki_en_Financial_crisis | sí | 2026-12-03 | wikimedia |
| wiki_en_Inflation | sí | 2026-12-03 | wikimedia |
| wiki_en_Recession | sí | 2026-12-03 | wikimedia |
| wiki_en_Ripple_Labs | sí | 2026-12-03 | wikimedia |
| wiki_en_Solana__blockchain_platform_ | sí | 2026-12-03 | wikimedia |
| wiki_en_Stock_market_crash | sí | 2026-12-03 | wikimedia |
| wiki_en_Unemployment | sí | 2026-12-03 | wikimedia |
| wiki_es_Crisis_económica | sí | 2026-12-03 | wikimedia |
| wiki_es_Desempleo | sí | 2026-12-03 | wikimedia |
| wiki_es_Devaluación | sí | 2026-12-03 | wikimedia |
| wiki_es_Inflación | sí | 2026-12-03 | wikimedia |
| wiki_es_Recesión | sí | 2026-12-03 | wikimedia |
