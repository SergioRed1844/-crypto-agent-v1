# 📡 Radar EB — tablero

Última corrida: **2026-12-05T05:53:24+00:00 UTC** · 56 activos · contexto v4.2: **RISK_OFF** · último resumen: 2026-12-04

Agente 2: **solo alertas**, no opera. Modelo de Bayes empírico sobre setups del corpus de microcomportamientos. Detalle del método: `docs/RADAR_EB.md` · validación: `data/radar/BACKTEST.md`.

## Candidatos de la última corrida

| Nivel | Activo | Setup | Disparo | H | P | Día cualquiera | Neto esp. |
|---|---|---|---|---|---|---|---|
| VIGILANCIA | BTC | Pánico sin daño real | 2026-12-03 | 7 d | 40% | 39% | +0.4% |
| VIGILANCIA | BTC | Capitulación con miedo extremo | 2026-12-04 | 7 d | 39% | 39% | +0.5% |
| VIGILANCIA | ETH | Pánico sin daño real | 2026-12-04 | 7 d | 42% | 41% | +0.5% |
| VIGILANCIA | SOL | Pánico sin daño real | 2026-12-04 | 7 d | 42% | 41% | +1.2% |
| VIGILANCIA | XRP | Pánico sin daño real | 2026-12-03 | 7 d | 36% | 36% | +0.5% |
| VIGILANCIA | ADA | Pánico sin daño real | 2026-12-04 | 7 d | 39% | 38% | +0.6% |
| VIGILANCIA | DOGE | Pánico sin daño real | 2026-12-04 | 7 d | 37% | 36% | +0.6% |
| VIGILANCIA | AVAX | Pánico sin daño real | 2026-12-04 | 7 d | 38% | 38% | +0.1% |
| VIGILANCIA | LINK | Pánico sin daño real | 2026-12-04 | 7 d | 43% | 42% | +0.9% |
| VIGILANCIA | LINK | Capitulación con miedo extremo | 2026-12-04 | 7 d | 42% | 42% | +1.0% |
| VIGILANCIA | DOT | Pánico sin daño real | 2026-12-04 | 7 d | 37% | 36% | -1.0% |
| VIGILANCIA | LTC | Pánico sin daño real | 2026-12-04 | 7 d | 40% | 39% | +0.1% |
| VIGILANCIA | TRX | Pánico sin daño real | 2026-12-04 | 7 d | 40% | 40% | +0.7% |
| VIGILANCIA | BCH | Pánico sin daño real | 2026-12-04 | 7 d | 39% | 38% | +0.3% |

## Alertas enviadas (últimas 15)

| Enviada | Activo | Setup | H | P | Resultado |
|---|---|---|---|---|---|
| 2026-11-20T21:47 | XLK | Pánico sin daño real | 30 d | 44% | en curso |
| 2026-11-20T21:47 | XLI | Pánico sin daño real | 30 d | 41% | en curso |
| 2026-11-19T22:08 | GLD | Capitulación con miedo extremo | 7 d | 34% | ganó (+2.1%) |
| 2026-11-05T22:13 | NVDA | Pánico sin daño real | 30 d | 56% | en curso |
| 2026-11-05T22:13 | XLI | Pánico sin daño real | 30 d | 41% | en curso |
| 2026-11-05T22:13 | DIA | Pánico sin daño real | 30 d | 36% | en curso |

**Seguimiento:** 1 alertas cerradas: acierto real 100% vs predicho 34% · neto medio +2.1% · 5 en curso. (Con pocas alertas, la diferencia es ruido: se juzga el proceso, no el resultado.)

## Setups (modelo con toda la historia)

| Setup | Clase | H | Episodios | Crudo | Día cualquiera | Encogido | B (hacia 'sin ventaja') | Neto exceso |
|---|---|---|---|---|---|---|---|---|
| Atención + momentum semanal (cripto) | crypto | 7 d | 44 | 39% | 41% | 40% | 62% | +0.1% |
| Atención + momentum semanal (cripto) | crypto | 30 d | 24 | 35% | 42% | 40% | 75% | -0.1% |
| Atención + momentum semanal (cripto) | crypto | 90 d | 24 | 39% | 44% | 43% | 74% | -0.0% |
| Capitulación con miedo extremo | bmv | 7 d | 84 | 37% | 25% | 29% | 64% | +0.2% |
| Capitulación con miedo extremo | bmv | 30 d | 54 | 47% | 35% | 38% | 72% | +0.2% |
| Capitulación con miedo extremo | bmv | 90 d | 54 | 56% | 44% | 47% | 72% | +0.2% |
| Capitulación con miedo extremo | crypto | 7 d | 27 | 39% | 40% | 39% | 86% | +0.0% |
| Capitulación con miedo extremo | crypto | 30 d | 21 | 28% | 42% | 40% | 90% | -0.0% |
| Capitulación con miedo extremo | crypto | 90 d | 21 | 38% | 43% | 43% | 88% | -0.0% |
| Capitulación con miedo extremo | us | 7 d | 75 | 54% | 30% | 39% | 59% | +0.7% |
| Capitulación con miedo extremo | us | 30 d | 41 | 54% | 37% | 42% | 73% | +0.3% |
| Capitulación con miedo extremo | us | 90 d | 41 | 58% | 45% | 48% | 73% | +0.1% |
| Choque del peso con BMV castigada | bmv | 7 d | 101 | 33% | 28% | 31% | 48% | +0.0% |
| Choque del peso con BMV castigada | bmv | 30 d | 75 | 45% | 36% | 41% | 52% | +0.6% |
| Choque del peso con BMV castigada | bmv | 90 d | 74 | 47% | 44% | 46% | 53% | +0.4% |
| Reversión tras choque político/comercial | bmv | 7 d | 9 | 31% | 25% | 26% | 91% | -0.1% |
| Reversión tras choque político/comercial | bmv | 30 d | 9 | 54% | 34% | 36% | 90% | +0.4% |
| Reversión tras choque político/comercial | bmv | 90 d | 9 | 54% | 42% | 43% | 90% | +0.3% |
| Reversión tras choque político/comercial | crypto | 7 d | 4 | 38% | 40% | 40% | 96% | -0.1% |
| Reversión tras choque político/comercial | crypto | 30 d | 4 | 43% | 42% | 42% | 96% | +0.0% |
| Reversión tras choque político/comercial | crypto | 90 d | 4 | 33% | 45% | 44% | 96% | +0.0% |
| Reversión tras choque político/comercial | us | 7 d | 10 | 28% | 29% | 29% | 89% | -0.3% |
| Reversión tras choque político/comercial | us | 30 d | 8 | 50% | 36% | 38% | 89% | +0.4% |
| Reversión tras choque político/comercial | us | 90 d | 8 | 64% | 44% | 46% | 90% | +0.4% |
| Miedo de hogares (FEARS) alto | bmv | 7 d | 3 | 38% | 16% | 16% | 98% | +0.0% |
| Miedo de hogares (FEARS) alto | bmv | 30 d | 3 | 38% | 26% | 26% | 98% | +0.0% |
| Miedo de hogares (FEARS) alto | bmv | 90 d | 3 | 62% | 34% | 35% | 98% | +0.1% |
| Miedo de hogares (FEARS) alto | us | 7 d | 13 | 39% | 24% | 25% | 92% | +0.1% |
| Miedo de hogares (FEARS) alto | us | 30 d | 11 | 43% | 32% | 33% | 93% | +0.2% |
| Miedo de hogares (FEARS) alto | us | 90 d | 11 | 48% | 39% | 40% | 93% | +0.1% |
| Pánico sin daño real | bmv | 7 d | 49 | 38% | 27% | 31% | 61% | +0.4% |
| Pánico sin daño real | bmv | 30 d | 36 | 49% | 36% | 40% | 67% | +0.1% |
| Pánico sin daño real | bmv | 90 d | 36 | 47% | 43% | 44% | 67% | +0.0% |
| Pánico sin daño real | crypto | 7 d | 24 | 43% | 41% | 41% | 75% | -0.1% |
| Pánico sin daño real | crypto | 30 d | 19 | 26% | 43% | 40% | 83% | -0.3% |
| Pánico sin daño real | crypto | 90 d | 19 | 42% | 46% | 45% | 79% | -0.2% |
| Pánico sin daño real | us | 7 d | 87 | 41% | 26% | 35% | 38% | +0.3% |
| Pánico sin daño real | us | 30 d | 61 | 48% | 34% | 41% | 46% | +0.9% |
| Pánico sin daño real | us | 90 d | 61 | 47% | 41% | 45% | 46% | +0.7% |
| Retroceso dentro de tendencia alcista | bmv | 7 d | 497 | 36% | 29% | 35% | 17% | +0.5% |
| Retroceso dentro de tendencia alcista | bmv | 30 d | 223 | 39% | 38% | 39% | 30% | +0.3% |
| Retroceso dentro de tendencia alcista | bmv | 90 d | 221 | 46% | 45% | 46% | 30% | +0.4% |
| Retroceso dentro de tendencia alcista | crypto | 7 d | 80 | 45% | 41% | 43% | 54% | +0.2% |
| Retroceso dentro de tendencia alcista | crypto | 30 d | 42 | 39% | 42% | 41% | 69% | +0.0% |
| Retroceso dentro de tendencia alcista | crypto | 90 d | 40 | 40% | 44% | 43% | 70% | +0.0% |
| Retroceso dentro de tendencia alcista | us | 7 d | 424 | 38% | 33% | 37% | 19% | +0.3% |
| Retroceso dentro de tendencia alcista | us | 30 d | 201 | 41% | 39% | 41% | 32% | +0.3% |
| Retroceso dentro de tendencia alcista | us | 90 d | 199 | 48% | 45% | 47% | 32% | +0.5% |

## Salud de fuentes

| Serie | OK | Último | Nota |
|---|---|---|---|
| AAPL | sí | 2026-12-04 | caché yahoo |
| AC.MX | sí | 2026-12-04 | caché yahoo |
| ADA | sí | 2026-12-05 | caché binance |
| ALSEA.MX | sí | 2026-12-04 | caché yahoo |
| AMXB.MX | sí | 2026-12-04 | caché yahoo |
| AMZN | sí | 2026-12-04 | caché yahoo |
| ASURB.MX | sí | 2026-12-04 | caché yahoo |
| AVAX | sí | 2026-12-05 | caché binance |
| BBAJIOO.MX | sí | 2026-12-04 | caché yahoo |
| BCH | sí | 2026-12-05 | caché binance |
| BIMBOA.MX | sí | 2026-12-04 | caché yahoo |
| BTC | sí | 2026-12-05 | caché binance |
| CEMEXCPO.MX | sí | 2026-12-04 | caché yahoo |
| DIA | sí | 2026-12-04 | caché yahoo |
| DOGE | sí | 2026-12-05 | caché binance |
| DOT | sí | 2026-12-05 | caché binance |
| ETH | sí | 2026-12-05 | caché binance |
| FEMSAUBD.MX | sí | 2026-12-04 | caché yahoo |
| GAPB.MX | sí | 2026-12-04 | caché yahoo |
| GFNORTEO.MX | sí | 2026-12-04 | caché yahoo |
| GLD | sí | 2026-12-04 | caché yahoo |
| GMEXICOB.MX | sí | 2026-12-04 | caché yahoo |
| GOOGL | sí | 2026-12-04 | caché yahoo |
| GRUMAB.MX | sí | 2026-12-04 | caché yahoo |
| IWM | sí | 2026-12-04 | caché yahoo |
| JPM | sí | 2026-12-04 | caché yahoo |
| KIMBERA.MX | sí | 2026-12-04 | caché yahoo |
| KOFUBL.MX | sí | 2026-12-04 | caché yahoo |
| LINK | sí | 2026-12-05 | caché binance |
| LIVEPOLC-1.MX | sí | 2026-12-04 | caché yahoo |
| LTC | sí | 2026-12-05 | caché binance |
| META | sí | 2026-12-04 | caché yahoo |
| MSFT | sí | 2026-12-04 | caché yahoo |
| MXN=X | sí | 2026-12-04 | caché yahoo |
| NAFTRACISHRS.MX | sí | 2026-12-04 | caché yahoo |
| NVDA | sí | 2026-12-04 | caché yahoo |
| OMAB.MX | sí | 2026-12-04 | caché yahoo |
| ORBIA.MX | sí | 2026-12-04 | caché yahoo |
| PINFRA.MX | sí | 2026-12-04 | caché yahoo |
| QQQ | sí | 2026-12-04 | caché yahoo |
| SMH | sí | 2026-12-04 | caché yahoo |
| SOL | sí | 2026-12-05 | caché binance |
| SPY | sí | 2026-12-04 | caché yahoo |
| TRX | sí | 2026-12-05 | caché binance |
| TSLA | sí | 2026-12-04 | caché yahoo |
| WALMEX.MX | sí | 2026-12-04 | caché yahoo |
| WMT | sí | 2026-12-04 | caché yahoo |
| XLE | sí | 2026-12-04 | caché yahoo |
| XLF | sí | 2026-12-04 | caché yahoo |
| XLI | sí | 2026-12-04 | caché yahoo |
| XLK | sí | 2026-12-04 | caché yahoo |
| XLP | sí | 2026-12-04 | caché yahoo |
| XLU | sí | 2026-12-04 | caché yahoo |
| XLV | sí | 2026-12-04 | caché yahoo |
| XLY | sí | 2026-12-04 | caché yahoo |
| XOM | sí | 2026-12-04 | caché yahoo |
| XRP | sí | 2026-12-05 | caché binance |
| ^MXX | sí | 2026-12-04 | caché yahoo |
| ^VIX | sí | 2026-12-04 | caché yahoo |
| contexto_v42 | sí | 2026-12-05T04:53:33Z | RISK_OFF |
| fear_greed | sí | 2026-12-05 | alternative.me |
| wiki_en_Bankruptcy | sí | 2026-12-04 | wikimedia |
| wiki_en_Bitcoin | sí | 2026-12-04 | wikimedia |
| wiki_en_Cryptocurrency | sí | 2026-12-04 | wikimedia |
| wiki_en_Dogecoin | sí | 2026-12-04 | wikimedia |
| wiki_en_Ethereum | sí | 2026-12-04 | wikimedia |
| wiki_en_Financial_crisis | sí | 2026-12-04 | wikimedia |
| wiki_en_Inflation | sí | 2026-12-04 | wikimedia |
| wiki_en_Recession | sí | 2026-12-04 | wikimedia |
| wiki_en_Ripple_Labs | sí | 2026-12-04 | wikimedia |
| wiki_en_Solana__blockchain_platform_ | sí | 2026-12-04 | wikimedia |
| wiki_en_Stock_market_crash | sí | 2026-12-04 | wikimedia |
| wiki_en_Unemployment | sí | 2026-12-04 | wikimedia |
| wiki_es_Crisis_económica | sí | 2026-12-04 | wikimedia |
| wiki_es_Desempleo | sí | 2026-12-04 | wikimedia |
| wiki_es_Devaluación | sí | 2026-12-04 | wikimedia |
| wiki_es_Inflación | sí | 2026-12-04 | wikimedia |
| wiki_es_Recesión | sí | 2026-12-04 | wikimedia |

_Señal estadística para que TÚ la revises. No es asesoría financiera ni una orden; el Radar no opera y no tiene llaves de ningún exchange. Probabilidades históricas encogidas, no garantías._
