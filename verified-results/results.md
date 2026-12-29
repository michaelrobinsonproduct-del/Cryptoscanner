# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T15:53:50.590905+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52556563431
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3c3bba0f9bbc74e8af31cf6bc5e92d03c0b020c (atomic ledger/results publication)
**Ledger generation:** 5821 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 844.9 | 85.973 | 76.098 | +3.41% | +1.12% | 1.43x | 5.6 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09511 | 82.899 | 90.999 | +7.47% | -0.38% | 0.38x | 2.1 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.5381 | 80.355 | 69.605 | +9.22% | +2.06% | 1.05x | 16.3 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0584 | 79.302 | 79.062 | +7.16% | -1.48% | 1.77x | 17.1 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | PENGU/USD | 0.003448 | 71.953 | 79.019 | +8.74% | -0.76% | 0.67x | 8.7 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VVV/USD | 36.951 | 71.654 | 56.236 | +0.64% | +0.08% | 2.76x | 6.5 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10791 | 64.150 | 51.551 | +1.22% | -0.48% | 2.65x | 6.5 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.227 | 59.473 | 60.033 | +0.94% | +0.28% | 0.80x | 3.1 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 40.03 | 53.672 | 57.442 | +0.53% | -0.07% | 0.66x | 2.5 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.103605 | 52.565 | 57.898 | +3.83% | +0.30% | 0.32x | 4.0 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | XMR/USD | 397.65 | 51.685 | 52.541 | +1.13% | +0.36% | 0.73x | 4.0 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | FIL/USD | 0.437 | 44.929 | 53.878 | +4.35% | -1.22% | 0.71x | 16.0 | 2026-12-29T15:53:43.646241+00:00 | Not calibrated | WEAK 22/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 90.999 | 0.09511 | -0.38% | 0.38x |
| 2 | STRK/USD | 79.062 | 0.0584 | -1.48% | 1.77x |
| 3 | PENGU/USD | 79.019 | 0.003448 | -0.76% | 0.67x |
| 4 | ZEC/USD | 76.098 | 844.9 | +1.12% | 1.43x |
| 5 | RIVER/USD | 69.605 | 1.5381 | +2.06% | 1.05x |
| 6 | NEAR/USD | 60.033 | 2.227 | +0.28% | 0.80x |
| 7 | CAP/USD | 57.898 | 0.103605 | +0.30% | 0.32x |
| 8 | LTC/USD | 57.442 | 40.03 | -0.07% | 0.66x |
| 9 | VVV/USD | 56.236 | 36.951 | +0.08% | 2.76x |
| 10 | FIL/USD | 53.878 | 0.437 | -1.22% | 0.71x |
| 11 | XMR/USD | 52.541 | 397.65 | +0.36% | 0.73x |
| 12 | ALGO/USD | 51.551 | 0.10791 | -0.48% | 2.65x |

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

- Persisted scans: 5821; predictions: 55923; observations: 3515317.
- Matured sampled outcomes across 1/6/24/48h: 170237; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52556563431 · **Generation:** 5821 · **Legacy run:** 52556563431
**Main quote time:** 2026-12-29T15:53:50.590905+00:00 · **Legacy report time:** 2026-12-29T15:54:33.688114+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 844.9 | 85.97 | +1.12% | 1.43x | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09511 | 82.90 | -0.38% | 0.38x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.5381 | 80.36 | +2.06% | 1.05x | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 4 | STRK/USD | 0.0584 | 79.30 | -1.48% | 1.77x | MODERATE 55/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | PENGU/USD | 0.003448 | 71.95 | -0.76% | 0.67x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | VVV/USD | 36.951 | 71.65 | +0.08% | 2.76x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | ALGO/USD | 0.10791 | 64.15 | -0.48% | 2.65x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.227 | 59.47 | +0.28% | 0.80x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 40.03 | 53.67 | -0.07% | 0.66x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CAP/USD | 0.103605 | 52.56 | +0.30% | 0.32x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 11 | XMR/USD | 397.65 | 51.68 | +0.36% | 0.73x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | FIL/USD | 0.437 | 44.93 | -1.22% | 0.71x | WEAK 22/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 848.62 | 88.46 | +1.12% | 1.43x | 29029 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.5335 | 78.00 | +2.06% | 1.05x | 3513 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
