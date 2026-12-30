# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T03:48:26.828792+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52673389015
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9703738c02eef2630484af4c5a28455f051d151a (atomic ledger/results publication)
**Ledger generation:** 5891 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.0929 | 77.061 | 76.987 | +3.71% | -0.32% | 1.17x | 2.2 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06246 | 72.339 | 83.569 | +6.44% | -0.61% | 0.18x | 15.9 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ETH/USD | 1542.88 | 71.834 | 57.465 | +0.44% | -0.13% | 3.70x | 1.2 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003397 | 65.324 | 66.784 | +3.66% | +0.12% | 0.80x | 5.9 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04214 | 63.176 | 61.788 | +3.26% | +0.12% | 1.08x | 11.9 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | VVV/USD | 36.349 | 62.510 | 65.476 | +1.95% | +0.67% | 0.37x | 6.3 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TAO/USD | 179.7678 | 58.164 | 63.224 | +1.49% | -0.16% | 0.58x | 4.4 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 65.34 | 56.949 | 60.286 | +0.86% | +0.34% | 0.50x | 1.5 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 875.41 | 55.763 | 61.443 | +1.22% | +0.13% | 0.37x | 4.2 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | KMNO/USD | 0.01827 | 51.363 | 43.640 | +2.58% | -1.46% | 3.92x | 11.0 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | ENSO/USD | 0.3237 | 39.805 | 41.418 | +2.63% | +0.09% | 0.79x | 15.5 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | AKT/USD | 0.3513 | 37.193 | 28.570 | +0.46% | -0.31% | 2.02x | 11.4 | 2026-12-30T03:48:19.110971+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 83.569 | 0.06246 | -0.61% | 0.18x |
| 2 | CC/USD | 76.987 | 0.0929 | -0.32% | 1.17x |
| 3 | PENGU/USD | 66.784 | 0.003397 | +0.12% | 0.80x |
| 4 | VVV/USD | 65.476 | 36.349 | +0.67% | 0.37x |
| 5 | TAO/USD | 63.224 | 179.7678 | -0.16% | 0.58x |
| 6 | NIGHT/USD | 61.788 | 0.04214 | +0.12% | 1.08x |
| 7 | ZEC/USD | 61.443 | 875.41 | +0.13% | 0.37x |
| 8 | HYPE/USD | 60.286 | 65.34 | +0.34% | 0.50x |
| 9 | ETH/USD | 57.465 | 1542.88 | -0.13% | 3.70x |
| 10 | KMNO/USD | 43.640 | 0.01827 | -1.46% | 3.92x |
| 11 | ENSO/USD | 41.418 | 0.3237 | +0.09% | 0.79x |
| 12 | AKT/USD | 28.570 | 0.3513 | -0.31% | 2.02x |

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

- Persisted scans: 5891; predictions: 56724; observations: 3557633.
- Matured sampled outcomes across 1/6/24/48h: 172831; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52673389015 · **Generation:** 5891 · **Legacy run:** 52673389015
**Main quote time:** 2026-12-30T03:48:26.828792+00:00 · **Legacy report time:** 2026-12-30T03:48:56.632172+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.0929 | 77.06 | -0.32% | 1.17x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD | 0.06246 | 72.34 | -0.61% | 0.18x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD | 1542.88 | 71.83 | -0.13% | 3.70x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | PENGU/USD | 0.003397 | 65.32 | +0.12% | 0.80x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04214 | 63.18 | +0.12% | 1.08x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 6 | VVV/USD | 36.349 | 62.51 | +0.67% | 0.37x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | TAO/USD | 179.7678 | 58.16 | -0.16% | 0.58x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | HYPE/USD | 65.34 | 56.95 | +0.34% | 0.50x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 875.41 | 55.76 | +0.13% | 0.37x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | KMNO/USD | 0.01827 | 51.36 | -1.46% | 3.92x | MODERATE 51/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | ENSO/USD | 0.3237 | 39.81 | +0.09% | 0.79x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 12 | AKT/USD | 0.3513 | 37.19 | -0.31% | 2.02x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04213 | 70.34 | +0.12% | 1.08x | 23474 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
