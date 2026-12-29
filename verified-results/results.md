# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T19:48:40.919946+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52599461541
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eb78cd13decb904c50fdc9c219b10aec9c0fd2b9 (atomic ledger/results publication)
**Ledger generation:** 5844 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0586 | 94.818 | 83.115 | +7.52% | -0.66% | 4.02x | 15.4 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.4183 | 83.447 | 64.050 | +4.44% | +0.88% | 3.48x | 7.1 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.11251 | 80.274 | 89.295 | +5.53% | -0.77% | 0.48x | 8.9 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZEC/USD | 843.92 | 71.944 | 75.433 | +3.29% | +0.05% | 0.63x | 5.2 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZRX/USD | 0.06612 | 66.341 | 70.909 | +9.02% | -0.12% | 0.60x | 13.6 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | RIVER/USD | 1.5467 | 65.447 | 67.496 | +9.83% | -0.68% | 1.13x | 21.4 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.243 | 59.091 | 62.442 | +1.67% | +0.14% | 0.60x | 8.5 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.9736 | 56.779 | 61.676 | +7.07% | +0.51% | 0.25x | 31.5 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.02975 | 43.302 | 49.102 | +2.80% | +0.30% | 0.27x | 3.4 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | WIF/USD | 0.1125 | 42.190 | 41.764 | +2.83% | -0.27% | 1.18x | 17.8 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.286379 | 35.189 | 41.657 | +0.73% | +0.05% | 0.33x | 1.4 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003193 | 35.141 | 40.309 | +0.69% | +0.09% | 0.44x | 9.4 | 2026-12-29T19:48:33.862010+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.295 | 0.11251 | -0.77% | 0.48x |
| 2 | STRK/USD | 83.115 | 0.0586 | -0.66% | 4.02x |
| 3 | ZEC/USD | 75.433 | 843.92 | +0.05% | 0.63x |
| 4 | ZRX/USD | 70.909 | 0.06612 | -0.12% | 0.60x |
| 5 | RIVER/USD | 67.496 | 1.5467 | -0.68% | 1.13x |
| 6 | PEARL/USD | 64.050 | 1.4183 | +0.88% | 3.48x |
| 7 | NEAR/USD | 62.442 | 2.243 | +0.14% | 0.60x |
| 8 | PIEVERSE/USD | 61.676 | 4.9736 | +0.51% | 0.25x |
| 9 | ZAMA/USD | 49.102 | 0.02975 | +0.30% | 0.27x |
| 10 | WIF/USD | 41.764 | 0.1125 | -0.27% | 1.18x |
| 11 | TRX/USD | 41.657 | 0.286379 | +0.05% | 0.33x |
| 12 | PENGU/USD | 40.309 | 0.003193 | +0.09% | 0.44x |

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

- Persisted scans: 5844; predictions: 56195; observations: 3529225.
- Matured sampled outcomes across 1/6/24/48h: 171128; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1150 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52599461541 · **Generation:** 5844 · **Legacy run:** 52599461541
**Main quote time:** 2026-12-29T19:48:40.919946+00:00 · **Legacy report time:** 2026-12-29T19:49:15.522503+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0586 | 94.82 | -0.66% | 4.02x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.4183 | 83.45 | +0.88% | 3.48x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ALGO/USD | 0.11251 | 80.27 | -0.77% | 0.48x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZEC/USD | 843.92 | 71.94 | +0.05% | 0.63x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZRX/USD | 0.06612 | 66.34 | -0.12% | 0.60x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 6 | RIVER/USD | 1.5467 | 65.45 | -0.68% | 1.13x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 7 | NEAR/USD | 2.243 | 59.09 | +0.14% | 0.60x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 4.9736 | 56.78 | +0.51% | 0.25x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 9 | ZAMA/USD | 0.02975 | 43.30 | +0.30% | 0.27x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 10 | WIF/USD | 0.1125 | 42.19 | -0.27% | 1.18x | WEAK 26/100 | EXTREME 86/100 | Do nothing |
| 11 | TRX/USD | 0.286379 | 35.19 | +0.05% | 0.33x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | PENGU/USD | 0.003193 | 35.14 | +0.09% | 0.44x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4238 | 95.33 | +0.88% | 3.48x | 12397 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | GRASS/USD | 0.3347 | 74.87 | +0.57% | 1.04x | 2735 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 3 | GENIUS/USD | 0.2124 | 58.97 | +0.72% | 1.02x | 983 | MODERATE 54/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
