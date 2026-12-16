# 📡 Radar EB — tablero

Última corrida: **2026-12-16T21:10:51+00:00 UTC** · 56 activos · contexto v4.2: **RISK_OFF** · último resumen: 2026-12-16

Agente 2: **solo alertas**, no opera. Modelo de Bayes empírico sobre setups del corpus de microcomportamientos. Detalle del método: `docs/RADAR_EB.md` · validación: `data/radar/BACKTEST.md`.

## Candidatos de la última corrida

| Nivel | Activo | Setup | Disparo | H | P | Día cualquiera | Neto esp. |
|---|---|---|---|---|---|---|---|
| VIGILANCIA | SOL | Capitulación con miedo extremo | 2026-12-15 | 7 d | 41% | 41% | +1.2% |
| VIGILANCIA | XRP | Capitulación con miedo extremo | 2026-12-14 | 7 d | 36% | 36% | +0.6% |
| VIGILANCIA | ADA | Capitulación con miedo extremo | 2026-12-14 | 7 d | 38% | 38% | +0.7% |
| VIGILANCIA | DOGE | Capitulación con miedo extremo | 2026-12-15 | 7 d | 36% | 36% | +0.7% |
| VIGILANCIA | XLV | Retroceso dentro de tendencia alcista | 2026-12-14 | 7 d | 24% | 21% | +0.2% |
| VIGILANCIA | XLP | Retroceso dentro de tendencia alcista | 2026-12-15 | 7 d | 19% | 17% | +0.2% |
| VIGILANCIA | WMT | Retroceso dentro de tendencia alcista | 2026-12-15 | 7 d | 31% | 27% | +0.3% |
| VIGILANCIA | PINFRA.MX | Retroceso dentro de tendencia alcista | 2026-12-14 | 7 d | 31% | 25% | +0.3% |
| VIGILANCIA | ALSEA.MX | Retroceso dentro de tendencia alcista | 2026-12-14 | 7 d | 36% | 30% | +0.2% |

## Alertas enviadas (últimas 15)

| Enviada | Activo | Setup | H | P | Resultado |
|---|---|---|---|---|---|
| 2026-11-20T21:47 | XLK | Pánico sin daño real | 30 d | 44% | en curso |
| 2026-11-20T21:47 | XLI | Pánico sin daño real | 30 d | 41% | en curso |
| 2026-11-19T22:08 | GLD | Capitulación con miedo extremo | 7 d | 34% | ganó (+2.1%) |
| 2026-11-05T22:13 | NVDA | Pánico sin daño real | 30 d | 56% | no (-31.6%) |
| 2026-11-05T22:13 | XLI | Pánico sin daño real | 30 d | 41% | no (+2.4%) |
| 2026-11-05T22:13 | DIA | Pánico sin daño real | 30 d | 36% | no (-0.9%) |

**Seguimiento:** 4 alertas cerradas: acierto real 25% vs predicho 42% · neto medio -7.0% · 2 en curso. (Con pocas alertas, la diferencia es ruido: se juzga el proceso, no el resultado.)

## Setups (modelo con toda la historia)

| Setup | Clase | H | Episodios | Crudo | Día cualquiera | Encogido | B (hacia 'sin ventaja') | Neto exceso |
|---|---|---|---|---|---|---|---|---|
| Atención + momentum semanal (cripto) | crypto | 7 d | 44 | 39% | 41% | 40% | 61% | +0.1% |
| Atención + momentum semanal (cripto) | crypto | 30 d | 24 | 35% | 41% | 40% | 74% | -0.1% |
| Atención + momentum semanal (cripto) | crypto | 90 d | 24 | 39% | 44% | 43% | 73% | -0.0% |
| Capitulación con miedo extremo | bmv | 7 d | 84 | 37% | 25% | 30% | 62% | +0.1% |
| Capitulación con miedo extremo | bmv | 30 d | 54 | 47% | 35% | 39% | 71% | +0.2% |
| Capitulación con miedo extremo | bmv | 90 d | 54 | 56% | 44% | 48% | 71% | +0.1% |
| Capitulación con miedo extremo | crypto | 7 d | 28 | 39% | 40% | 39% | 85% | +0.0% |
| Capitulación con miedo extremo | crypto | 30 d | 22 | 27% | 41% | 40% | 89% | -0.0% |
| Capitulación con miedo extremo | crypto | 90 d | 21 | 38% | 43% | 43% | 88% | -0.0% |
| Capitulación con miedo extremo | us | 7 d | 75 | 54% | 30% | 40% | 58% | +0.6% |
| Capitulación con miedo extremo | us | 30 d | 42 | 53% | 37% | 42% | 71% | +0.2% |
| Capitulación con miedo extremo | us | 90 d | 41 | 58% | 45% | 48% | 72% | +0.1% |
| Choque del peso con BMV castigada | bmv | 7 d | 101 | 33% | 28% | 31% | 47% | +0.0% |
| Choque del peso con BMV castigada | bmv | 30 d | 75 | 45% | 36% | 41% | 51% | +0.5% |
| Choque del peso con BMV castigada | bmv | 90 d | 74 | 47% | 44% | 46% | 51% | +0.3% |
| Reversión tras choque político/comercial | bmv | 7 d | 9 | 31% | 25% | 26% | 91% | -0.1% |
| Reversión tras choque político/comercial | bmv | 30 d | 9 | 54% | 34% | 36% | 90% | +0.3% |
| Reversión tras choque político/comercial | bmv | 90 d | 9 | 54% | 42% | 44% | 90% | +0.2% |
| Reversión tras choque político/comercial | crypto | 7 d | 4 | 38% | 40% | 40% | 96% | -0.1% |
| Reversión tras choque político/comercial | crypto | 30 d | 4 | 43% | 42% | 42% | 95% | +0.0% |
| Reversión tras choque político/comercial | crypto | 90 d | 4 | 33% | 44% | 44% | 96% | +0.0% |
| Reversión tras choque político/comercial | us | 7 d | 10 | 28% | 29% | 29% | 89% | -0.2% |
| Reversión tras choque político/comercial | us | 30 d | 8 | 50% | 36% | 38% | 89% | +0.3% |
| Reversión tras choque político/comercial | us | 90 d | 8 | 64% | 44% | 46% | 90% | +0.2% |
| Miedo de hogares (FEARS) alto | bmv | 7 d | 3 | 38% | 16% | 16% | 98% | +0.0% |
| Miedo de hogares (FEARS) alto | bmv | 30 d | 3 | 38% | 26% | 26% | 98% | +0.0% |
| Miedo de hogares (FEARS) alto | bmv | 90 d | 3 | 62% | 34% | 35% | 98% | +0.1% |
| Miedo de hogares (FEARS) alto | us | 7 d | 13 | 39% | 24% | 25% | 92% | +0.0% |
| Miedo de hogares (FEARS) alto | us | 30 d | 11 | 43% | 32% | 33% | 93% | +0.1% |
| Miedo de hogares (FEARS) alto | us | 90 d | 11 | 48% | 39% | 40% | 93% | +0.1% |
| Pánico sin daño real | bmv | 7 d | 49 | 38% | 27% | 31% | 60% | +0.3% |
| Pánico sin daño real | bmv | 30 d | 36 | 49% | 36% | 40% | 66% | +0.1% |
| Pánico sin daño real | bmv | 90 d | 36 | 47% | 43% | 45% | 66% | +0.0% |
| Pánico sin daño real | crypto | 7 d | 25 | 43% | 41% | 41% | 74% | -0.1% |
| Pánico sin daño real | crypto | 30 d | 20 | 25% | 43% | 39% | 82% | -0.3% |
| Pánico sin daño real | crypto | 90 d | 19 | 42% | 46% | 45% | 78% | -0.1% |
| Pánico sin daño real | us | 7 d | 87 | 41% | 26% | 35% | 37% | +0.3% |
| Pánico sin daño real | us | 30 d | 62 | 47% | 34% | 41% | 44% | +0.7% |
| Pánico sin daño real | us | 90 d | 61 | 47% | 41% | 45% | 45% | +0.6% |
| Retroceso dentro de tendencia alcista | bmv | 7 d | 497 | 36% | 29% | 35% | 16% | +0.5% |
| Retroceso dentro de tendencia alcista | bmv | 30 d | 223 | 39% | 38% | 39% | 29% | +0.3% |
| Retroceso dentro de tendencia alcista | bmv | 90 d | 222 | 46% | 45% | 46% | 28% | +0.3% |
| Retroceso dentro de tendencia alcista | crypto | 7 d | 80 | 45% | 41% | 43% | 52% | +0.2% |
| Retroceso dentro de tendencia alcista | crypto | 30 d | 42 | 39% | 42% | 41% | 68% | +0.0% |
| Retroceso dentro de tendencia alcista | crypto | 90 d | 41 | 39% | 44% | 42% | 69% | +0.0% |
| Retroceso dentro de tendencia alcista | us | 7 d | 425 | 38% | 33% | 37% | 18% | +0.3% |
| Retroceso dentro de tendencia alcista | us | 30 d | 201 | 41% | 39% | 41% | 31% | +0.2% |
| Retroceso dentro de tendencia alcista | us | 90 d | 200 | 48% | 45% | 47% | 30% | +0.3% |

## Salud de fuentes

| Serie | OK | Último | Nota |
|---|---|---|---|
| AAPL | sí | 2026-12-16 | caché yahoo |
| AC.MX | sí | 2026-12-16 | caché yahoo |
| ADA | sí | 2026-12-16 | caché binance |
| ALSEA.MX | sí | 2026-12-16 | caché yahoo |
| AMXB.MX | sí | 2026-12-16 | caché yahoo |
| AMZN | sí | 2026-12-16 | caché yahoo |
| ASURB.MX | sí | 2026-12-16 | caché yahoo |
| AVAX | sí | 2026-12-16 | caché binance |
| BBAJIOO.MX | sí | 2026-12-16 | caché yahoo |
| BCH | sí | 2026-12-16 | caché binance |
| BIMBOA.MX | sí | 2026-12-16 | caché yahoo |
| BTC | sí | 2026-12-16 | caché binance |
| CEMEXCPO.MX | sí | 2026-12-16 | caché yahoo |
| DIA | sí | 2026-12-16 | caché yahoo |
| DOGE | sí | 2026-12-16 | caché binance |
| DOT | sí | 2026-12-16 | caché binance |
| ETH | sí | 2026-12-16 | caché binance |
| FEMSAUBD.MX | sí | 2026-12-16 | caché yahoo |
| GAPB.MX | sí | 2026-12-16 | caché yahoo |
| GFNORTEO.MX | sí | 2026-12-16 | caché yahoo |
| GLD | sí | 2026-12-16 | caché yahoo |
| GMEXICOB.MX | sí | 2026-12-16 | caché yahoo |
| GOOGL | sí | 2026-12-16 | caché yahoo |
| GRUMAB.MX | sí | 2026-12-16 | caché yahoo |
| IWM | sí | 2026-12-16 | caché yahoo |
| JPM | sí | 2026-12-16 | caché yahoo |
| KIMBERA.MX | sí | 2026-12-16 | caché yahoo |
| KOFUBL.MX | sí | 2026-12-16 | caché yahoo |
| LINK | sí | 2026-12-16 | caché binance |
| LIVEPOLC-1.MX | sí | 2026-12-16 | caché yahoo |
| LTC | sí | 2026-12-16 | caché binance |
| META | sí | 2026-12-16 | caché yahoo |
| MSFT | sí | 2026-12-16 | caché yahoo |
| MXN=X | sí | 2026-12-16 | caché yahoo |
| NAFTRACISHRS.MX | sí | 2026-12-16 | caché yahoo |
| NVDA | sí | 2026-12-16 | caché yahoo |
| OMAB.MX | sí | 2026-12-16 | caché yahoo |
| ORBIA.MX | sí | 2026-12-16 | caché yahoo |
| PINFRA.MX | sí | 2026-12-16 | caché yahoo |
| QQQ | sí | 2026-12-16 | caché yahoo |
| SMH | sí | 2026-12-16 | caché yahoo |
| SOL | sí | 2026-12-16 | caché binance |
| SPY | sí | 2026-12-16 | caché yahoo |
| TRX | sí | 2026-12-16 | caché binance |
| TSLA | sí | 2026-12-16 | caché yahoo |
| WALMEX.MX | sí | 2026-12-16 | caché yahoo |
| WMT | sí | 2026-12-16 | caché yahoo |
| XLE | sí | 2026-12-16 | caché yahoo |
| XLF | sí | 2026-12-16 | caché yahoo |
| XLI | sí | 2026-12-16 | caché yahoo |
| XLK | sí | 2026-12-16 | caché yahoo |
| XLP | sí | 2026-12-16 | caché yahoo |
| XLU | sí | 2026-12-16 | caché yahoo |
| XLV | sí | 2026-12-16 | caché yahoo |
| XLY | sí | 2026-12-16 | caché yahoo |
| XOM | sí | 2026-12-16 | caché yahoo |
| XRP | sí | 2026-12-16 | caché binance |
| ^MXX | sí | 2026-12-16 | caché yahoo |
| ^VIX | sí | 2026-12-16 | caché yahoo |
| contexto_v42 | sí | 2026-12-16T20:10:37Z | RISK_OFF |
| fear_greed | sí | 2026-12-16 | alternative.me |
| wiki_en_Bankruptcy | sí | 2026-12-15 | wikimedia |
| wiki_en_Bitcoin | sí | 2026-12-15 | wikimedia |
| wiki_en_Cryptocurrency | sí | 2026-12-15 | wikimedia |
| wiki_en_Dogecoin | sí | 2026-12-15 | wikimedia |
| wiki_en_Ethereum | sí | 2026-12-15 | wikimedia |
| wiki_en_Financial_crisis | sí | 2026-12-15 | wikimedia |
| wiki_en_Inflation | sí | 2026-12-15 | wikimedia |
| wiki_en_Recession | sí | 2026-12-15 | wikimedia |
| wiki_en_Ripple_Labs | sí | 2026-12-15 | wikimedia |
| wiki_en_Solana__blockchain_platform_ | sí | 2026-12-15 | wikimedia |
| wiki_en_Stock_market_crash | sí | 2026-12-15 | wikimedia |
| wiki_en_Unemployment | sí | 2026-12-15 | wikimedia |
| wiki_es_Crisis_económica | sí | 2026-12-15 | wikimedia |
| wiki_es_Desempleo | sí | 2026-12-15 | wikimedia |
| wiki_es_Devaluación | sí | 2026-12-15 | wikimedia |
| wiki_es_Inflación | sí | 2026-12-15 | wikimedia |
| wiki_es_Recesión | sí | 2026-12-15 | wikimedia |

_Señal estadística para que TÚ la revises. No es asesoría financiera ni una orden; el Radar no opera y no tiene llaves de ningún exchange. Probabilidades históricas encogidas, no garantías._
