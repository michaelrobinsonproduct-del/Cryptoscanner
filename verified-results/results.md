# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T12:55:39.903393+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49111595585
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 781c443291320edd450ee941746d16b6454021da (atomic ledger/results publication)
**Ledger generation:** 4006 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.0242 | 84.728 | 70.939 | +8.62% | +0.79% | 1.98x | 24.8 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 3.9283 | 77.865 | 64.059 | +3.74% | -0.24% | 2.67x | 3.8 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78213 | 71.413 | 58.371 | +0.64% | -0.13% | 2.37x | 2.2 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.02 | 71.207 | 73.787 | +2.92% | -0.13% | 0.81x | 3.3 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.7427 | 69.460 | 73.126 | +11.12% | +0.60% | 0.33x | 9.9 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.86762 | 66.193 | 59.872 | +5.03% | +1.07% | 1.10x | 40.7 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 7 | LINK/USD | 7.20073 | 60.256 | 49.370 | +1.04% | -0.19% | 2.19x | 1.8 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5094 | 59.982 | 63.451 | +1.46% | -0.12% | 0.71x | 3.6 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 40.3 | 57.588 | 61.842 | +1.15% | -0.10% | 0.62x | 2.5 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 57.45 | 56.237 | 58.544 | +0.63% | -0.12% | 0.83x | 1.7 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 719.49 | 55.492 | 58.933 | +0.77% | -0.26% | 0.79x | 2.9 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1471.86 | 54.526 | 61.144 | +0.98% | -0.08% | 0.38x | 1.5 | 2026-12-13T12:55:33.106319+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 73.787 | 61.02 | -0.13% | 0.81x |
| 2 | PIEVERSE/USD | 73.126 | 4.7427 | +0.60% | 0.33x |
| 3 | KAS/USD | 70.939 | 0.0242 | +0.79% | 1.98x |
| 4 | UNI/USD | 64.059 | 3.9283 | -0.24% | 2.67x |
| 5 | NEAR/USD | 63.451 | 2.5094 | -0.12% | 0.71x |
| 6 | LTC/USD | 61.842 | 40.3 | -0.10% | 0.62x |
| 7 | ETH/USD | 61.144 | 1471.86 | -0.08% | 0.38x |
| 8 | DGAI/USD | 59.872 | 0.86762 | +1.07% | 1.10x |
| 9 | ZEC/USD | 58.933 | 719.49 | -0.26% | 0.79x |
| 10 | SOL/USD | 58.544 | 57.45 | -0.12% | 0.83x |
| 11 | XRP/USD | 58.371 | 0.78213 | -0.13% | 2.37x |
| 12 | LINK/USD | 49.370 | 7.20073 | -0.19% | 2.19x |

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

- Persisted scans: 4006; predictions: 38300; observations: 2423968.
- Matured sampled outcomes across 1/6/24/48h: 112303; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 947 (sampled only; not a success-rate estimate).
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

**Writer:** 49111595585 · **Generation:** 4006 · **Legacy run:** 49111595585
**Main quote time:** 2026-12-13T12:55:39.903393+00:00 · **Legacy report time:** 2026-12-13T12:56:27.257979+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.0242 | 84.73 | +0.79% | 1.98x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | UNI/USD | 3.9283 | 77.87 | -0.24% | 2.67x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.78213 | 71.41 | -0.13% | 2.37x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 61.02 | 71.21 | -0.13% | 0.81x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | PIEVERSE/USD | 4.7427 | 69.46 | +0.60% | 0.33x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.86762 | 66.19 | +1.07% | 1.10x | MODERATE 63/100 | VERY_HIGH 84/100 | Watch |
| 7 | LINK/USD | 7.20073 | 60.26 | -0.19% | 2.19x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.5094 | 59.98 | -0.12% | 0.71x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 40.3 | 57.59 | -0.10% | 0.62x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 57.45 | 56.24 | -0.12% | 0.83x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | ZEC/USD | 719.49 | 55.49 | -0.26% | 0.79x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | ETH/USD | 1471.86 | 54.53 | -0.08% | 0.38x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.86785 | 82.57 | +1.07% | 1.10x | 37013 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | KAS/USD ⭐ | 0.0242 | 81.32 | +0.79% | 1.98x | 4337 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** KAS/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
