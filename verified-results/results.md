# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T01:06:26.231190+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47458312277
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4d83a6921b8b8a8dc8cd501f92dbc93e3d029ab3 (atomic ledger/results publication)
**Ledger generation:** 3063 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03456 | 83.701 | 89.846 | +7.70% | -1.63% | 1.20x | 20.3 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 2 | PAXG/USD | 3761.05 | 71.003 | 56.062 | +0.31% | -0.01% | 2.79x | 2.3 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.81542 | 45.636 | 45.808 | +1.49% | +0.14% | 0.92x | 16.8 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XAUT/USD | 3758.6 | 43.928 | 46.783 | +0.30% | -0.01% | 0.72x | 0.5 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | BIGTIME/USD | 0.004698 | 40.177 | 60.420 | +6.03% | -3.27% | 0.61x | 27.8 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04142 | 39.022 | 50.329 | +3.55% | -1.25% | 0.49x | 17.0 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 20/100 | EXTREME 91/100 | Do nothing | WATCH |
| 7 | SHX/USD | 0.003048 | 37.295 | 26.767 | +0.30% | +0.20% | 1.95x | 13.1 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003218 | 20.932 | 28.668 | +1.20% | -0.37% | 0.41x | 24.9 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | LIGHTER/USD | 2.093 | 19.405 | 33.697 | +1.65% | -3.17% | 1.16x | 38.6 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 5/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 10 | ZRO/USD | 0.706 | 19.230 | 33.168 | +0.57% | -1.67% | 0.44x | 28.4 | 2026-12-05T01:06:21.975606+00:00 | Not calibrated | WEAK 5/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 89.846 | 0.03456 | -1.63% | 1.20x |
| 2 | BIGTIME/USD | 60.420 | 0.004698 | -3.27% | 0.61x |
| 3 | PAXG/USD | 56.062 | 3761.05 | -0.01% | 2.79x |
| 4 | SKY/USD | 50.329 | 0.04142 | -1.25% | 0.49x |
| 5 | XAUT/USD | 46.783 | 3758.6 | -0.01% | 0.72x |
| 6 | DGAI/USD | 45.808 | 0.81542 | +0.14% | 0.92x |
| 7 | LIGHTER/USD | 33.697 | 2.093 | -3.17% | 1.16x |
| 8 | ZRO/USD | 33.168 | 0.706 | -1.67% | 0.44x |
| 9 | BILL/USD | 28.668 | 0.003218 | -0.37% | 0.41x |
| 10 | SHX/USD | 26.767 | 0.003048 | +0.20% | 1.95x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 3063; predictions: 27798; observations: 1857653.
- Matured sampled outcomes across 1/6/24/48h: 76958; gap abstentions: 30701. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47458312277 · **Generation:** 3063 · **Legacy run:** 47458312277
**Main quote time:** 2026-12-05T01:06:26.231190+00:00 · **Legacy report time:** 2026-12-05T01:06:57.996405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03456 | 83.70 | -1.63% | 1.20x | WEAK 42/100 | VERY_HIGH 84/100 | Do nothing |
| 2 | PAXG/USD | 3761.05 | 71.00 | -0.01% | 2.79x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.81542 | 45.64 | +0.14% | 0.92x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | XAUT/USD | 3758.6 | 43.93 | -0.01% | 0.72x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | BIGTIME/USD | 0.004698 | 40.18 | -3.27% | 0.61x | WEAK 15/100 | EXTREME 97/100 | Do nothing |
| 6 | SKY/USD | 0.04142 | 39.02 | -1.25% | 0.49x | WEAK 20/100 | EXTREME 91/100 | Do nothing |
| 7 | SHX/USD ⭐ | 0.003048 | 37.29 | +0.20% | 1.95x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 8 | BILL/USD | 0.003218 | 20.93 | -0.37% | 0.41x | WEAK 5/100 | EXTREME 93/100 | Do nothing |
| 9 | LIGHTER/USD | 2.093 | 19.40 | -3.17% | 1.16x | WEAK 5/100 | VERY_HIGH 84/100 | Do nothing |
| 10 | ZRO/USD | 0.706 | 19.23 | -1.67% | 0.44x | WEAK 5/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD ⭐ | 0.003049 | 28.58 | +0.20% | 1.95x | 2336 | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SHX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
