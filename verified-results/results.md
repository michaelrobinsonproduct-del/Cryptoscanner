# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T15:40:28.369029+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52991636123
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b2ebe406d8ed3ab9ae8c6cc39836b655ef4d73e (atomic ledger/results publication)
**Ledger generation:** 6063 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.51 | 97.919 | 98.579 | +6.56% | -0.38% | 1.12x | 2.8 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ZEC/USD | 1034.9 | 91.369 | 97.598 | +6.32% | -0.11% | 0.43x | 3.3 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07936 | 87.802 | 90.527 | +7.84% | +0.45% | 0.50x | 18.9 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ACU/USD | 0.112 | 85.853 | 75.499 | +6.57% | +0.63% | 1.72x | 9.0 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1620.14 | 65.433 | 65.458 | +1.60% | -0.35% | 1.17x | 1.5 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003622 | 61.856 | 74.578 | +4.02% | -1.15% | 0.30x | 8.3 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | XBT/USD | 50120.7 | 56.847 | 57.417 | +0.35% | -0.34% | 1.11x | 0.0 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.9693 | 55.286 | 67.063 | +5.84% | -0.63% | 0.13x | 13.4 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | LTC/USD | 40.8 | 54.930 | 64.929 | +1.59% | -0.32% | 0.16x | 2.5 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LIGHTER/USD | 2.418 | 53.804 | 41.068 | +0.50% | -0.45% | 3.51x | 12.4 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ADA/USD | 0.127229 | 46.475 | 54.360 | +0.57% | -0.56% | 0.49x | 5.7 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.003571 | 43.653 | 38.465 | +0.53% | -0.08% | 1.56x | 5.6 | 2026-12-31T15:40:19.778519+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.579 | 70.51 | -0.38% | 1.12x |
| 2 | ZEC/USD | 97.598 | 1034.9 | -0.11% | 0.43x |
| 3 | STRK/USD | 90.527 | 0.07936 | +0.45% | 0.50x |
| 4 | ACU/USD | 75.499 | 0.112 | +0.63% | 1.72x |
| 5 | PUMP/USD | 74.578 | 0.003622 | -1.15% | 0.30x |
| 6 | ATOM/USD | 67.063 | 0.9693 | -0.63% | 0.13x |
| 7 | ETH/USD | 65.458 | 1620.14 | -0.35% | 1.17x |
| 8 | LTC/USD | 64.929 | 40.8 | -0.32% | 0.16x |
| 9 | XBT/USD | 57.417 | 50120.7 | -0.34% | 1.11x |
| 10 | ADA/USD | 54.360 | 0.127229 | -0.56% | 0.49x |
| 11 | LIGHTER/USD | 41.068 | 2.418 | -0.45% | 3.51x |
| 12 | PENGU/USD | 38.465 | 0.003571 | -0.08% | 1.56x |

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

- Persisted scans: 6063; predictions: 58776; observations: 3661658.
- Matured sampled outcomes across 1/6/24/48h: 181052; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1272 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52991636123 · **Generation:** 6063 · **Legacy run:** 52991636123
**Main quote time:** 2026-12-31T15:40:28.369029+00:00 · **Legacy report time:** 2026-12-31T15:41:04.445012+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.51 | 97.92 | -0.38% | 1.12x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 2 | ZEC/USD | 1034.9 | 91.37 | -0.11% | 0.43x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.07936 | 87.80 | +0.45% | 0.50x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 4 | ACU/USD ⭐ | 0.112 | 85.85 | +0.63% | 1.72x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 5 | ETH/USD | 1620.14 | 65.43 | -0.35% | 1.17x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | PUMP/USD | 0.003622 | 61.86 | -1.15% | 0.30x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 7 | XBT/USD | 50120.7 | 56.85 | -0.34% | 1.11x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | ATOM/USD | 0.9693 | 55.29 | -0.63% | 0.13x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 9 | LTC/USD | 40.8 | 54.93 | -0.32% | 0.16x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LIGHTER/USD | 2.418 | 53.80 | -0.45% | 3.51x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 11 | ADA/USD | 0.127229 | 46.47 | -0.56% | 0.49x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PENGU/USD | 0.003571 | 43.65 | -0.08% | 1.56x | WEAK 42/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.1115 | 77.73 | +0.63% | 1.72x | 13454 | STRONG 94/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ACU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
