# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T14:25:21.294180+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48801120215
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 744160b65e9ec22254e61fb26b26c8bbb7f2e9d1 (atomic ledger/results publication)
**Ledger generation:** 3801 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.025151 | 87.169 | 71.712 | +8.36% | +0.09% | 2.51x | 8.4 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.325 | 82.611 | 70.461 | +6.94% | +0.34% | 2.05x | 30.9 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 37.26 | 76.313 | 74.866 | +3.41% | +0.35% | 0.97x | 8.1 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09792 | 65.315 | 60.769 | +1.41% | +0.88% | 1.02x | 8.2 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LUNA/USD | 3.974e-05 | 59.673 | 44.799 | +2.19% | -0.03% | 10.95x | 2.5 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ADA/USD | 0.124853 | 57.852 | 41.801 | +0.46% | +0.59% | 2.31x | 6.3 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DOT/USD | 0.55 | 56.678 | 52.143 | +3.17% | +0.26% | 1.33x | 7.3 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | UNI/USD | 3.7602 | 51.495 | 37.841 | +0.83% | +0.86% | 1.94x | 7.2 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0957 | 51.180 | 51.224 | +3.01% | +0.21% | 0.89x | 20.9 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | XAUT/USD | 3710.1 | 49.293 | 44.590 | +1.45% | +0.41% | 1.27x | 0.3 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XLM/USD | 0.118022 | 48.575 | 50.919 | +0.62% | +0.12% | 0.71x | 6.0 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | GBP/USD | 1.29417 | 48.473 | 56.841 | +0.29% | +0.00% | 0.16x | 0.4 | 2026-12-11T14:25:15.080315+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 74.866 | 37.26 | +0.35% | 0.97x |
| 2 | SENT/USD | 71.712 | 0.025151 | +0.09% | 2.51x |
| 3 | GRASS/USD | 70.461 | 0.325 | +0.34% | 2.05x |
| 4 | ALGO/USD | 60.769 | 0.09792 | +0.88% | 1.02x |
| 5 | GBP/USD | 56.841 | 1.29417 | +0.00% | 0.16x |
| 6 | DOT/USD | 52.143 | 0.55 | +0.26% | 1.33x |
| 7 | ENA/USD | 51.224 | 0.0957 | +0.21% | 0.89x |
| 8 | XLM/USD | 50.919 | 0.118022 | +0.12% | 0.71x |
| 9 | LUNA/USD | 44.799 | 3.974e-05 | -0.03% | 10.95x |
| 10 | XAUT/USD | 44.590 | 3710.1 | +0.41% | 1.27x |
| 11 | ADA/USD | 41.801 | 0.124853 | +0.59% | 2.31x |
| 12 | UNI/USD | 37.841 | 3.7602 | +0.86% | 1.94x |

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

- Persisted scans: 3801; predictions: 35863; observations: 2300747.
- Matured sampled outcomes across 1/6/24/48h: 102595; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48801120215 · **Generation:** 3801 · **Legacy run:** 48801120215
**Main quote time:** 2026-12-11T14:25:21.294180+00:00 · **Legacy report time:** 2026-12-11T14:25:59.946919+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025151 | 87.17 | +0.09% | 2.51x | STRONG 99/100 | HIGH 67/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.325 | 82.61 | +0.34% | 2.05x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 3 | LTC/USD | 37.26 | 76.31 | +0.35% | 0.97x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09792 | 65.31 | +0.88% | 1.02x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | LUNA/USD | 3.974e-05 | 59.67 | -0.03% | 10.95x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 6 | ADA/USD | 0.124853 | 57.85 | +0.59% | 2.31x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | DOT/USD ⭐ | 0.55 | 56.68 | +0.26% | 1.33x | STRONG 83/100 | HIGH 60/100 | Watch |
| 8 | UNI/USD | 3.7602 | 51.50 | +0.86% | 1.94x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | ENA/USD | 0.0957 | 51.18 | +0.21% | 0.89x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 10 | XAUT/USD | 3710.1 | 49.29 | +0.41% | 1.27x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 11 | XLM/USD | 0.118022 | 48.57 | +0.12% | 0.71x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | GBP/USD | 1.29417 | 48.47 | +0.00% | 0.16x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3252 | 81.75 | +0.34% | 2.05x | 3312 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.0252 | 76.85 | +0.09% | 2.51x | 4302 | STRONG 93/100 | HIGH 67/100 | Watch |
| 3 | LCX/USD | 0.0269 | 73.53 | +0.60% | 1.09x | 4804 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 4 | DOT/USD ⭐ | 0.55 | 68.36 | +0.26% | 1.33x | 11759 | STRONG 89/100 | HIGH 60/100 | Watch |
| 5 | TON/USD | 0.768 | 61.44 | +0.26% | 1.25x | 2143 | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 6 | ALGO/USD ⭐ | 0.09816 | 59.58 | +0.88% | 1.02x | 16125 | STRONG 70/100 | HIGH 68/100 | Watch |

**Same-run overlap:** SENT/USD, GRASS/USD, ALGO/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
