# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T13:49:49.888228+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48559641328
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91e4b8d572f392e23079a38c2066f4910d1d60ac (atomic ledger/results publication)
**Ledger generation:** 3684 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 584; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.101638 | 92.594 | 75.181 | +9.13% | +2.52% | 1.48x | 28.7 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 26.32 | 85.228 | 89.030 | +5.89% | -1.31% | 1.28x | 14.5 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | ZAMA/USD | 0.04222 | 81.434 | 53.232 | +3.86% | +2.64% | 4.34x | 9.5 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | STRONG 96/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | FET/USD | 0.0929 | 81.069 | 78.297 | +6.90% | +0.86% | 0.85x | 21.6 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | AAVE/USD | 94.47 | 75.605 | 61.926 | +1.95% | -0.26% | 4.85x | 6.4 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1014 | 67.557 | 51.567 | +1.20% | +0.20% | 5.62x | 19.7 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 7 | APE/USD | 0.05075 | 66.975 | 52.086 | +4.34% | +0.67% | 2.16x | 19.7 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5426 | 60.751 | 46.735 | +0.76% | -0.02% | 2.41x | 7.4 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2527 | 58.166 | 40.577 | +1.90% | +0.52% | 8.03x | 7.9 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Watch | WATCH |
| 10 | TAO/USD | 150.9132 | 54.824 | 53.944 | +0.53% | -0.37% | 1.27x | 9.5 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 11 | FIL/USD | 0.4036 | 47.382 | 32.010 | +0.37% | +0.07% | 6.88x | 7.4 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | MORPHO/USD | 1.30909 | 40.220 | 41.258 | +2.06% | +0.09% | 0.85x | 10.3 | 2026-12-10T13:49:41.116272+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.030 | 26.32 | -1.31% | 1.28x |
| 2 | FET/USD | 78.297 | 0.0929 | +0.86% | 0.85x |
| 3 | CAP/USD | 75.181 | 0.101638 | +2.52% | 1.48x |
| 4 | AAVE/USD | 61.926 | 94.47 | -0.26% | 4.85x |
| 5 | TAO/USD | 53.944 | 150.9132 | -0.37% | 1.27x |
| 6 | ZAMA/USD | 53.232 | 0.04222 | +2.64% | 4.34x |
| 7 | APE/USD | 52.086 | 0.05075 | +0.67% | 2.16x |
| 8 | ENA/USD | 51.567 | 0.1014 | +0.20% | 5.62x |
| 9 | DOT/USD | 46.735 | 0.5426 | -0.02% | 2.41x |
| 10 | MORPHO/USD | 41.258 | 1.30909 | +0.09% | 0.85x |
| 11 | TIA/USD | 40.577 | 0.2527 | +0.52% | 8.03x |
| 12 | FIL/USD | 32.010 | 0.4036 | +0.07% | 6.88x |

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

- Persisted scans: 3684; predictions: 34594; observations: 2231311.
- Matured sampled outcomes across 1/6/24/48h: 97563; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48559641328 · **Generation:** 3684 · **Legacy run:** 48559641328
**Main quote time:** 2026-12-10T13:49:49.888228+00:00 · **Legacy report time:** 2026-12-10T13:50:34.551462+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.101638 | 92.59 | +2.52% | 1.48x | STRONG 91/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 26.32 | 85.23 | -1.31% | 1.28x | MODERATE 48/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | ZAMA/USD ⭐ | 0.04222 | 81.43 | +2.64% | 4.34x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | FET/USD ⭐ | 0.0929 | 81.07 | +0.86% | 0.85x | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 5 | AAVE/USD ⭐ | 94.47 | 75.60 | -0.26% | 4.85x | STRONG 78/100 | HIGH 61/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1014 | 67.56 | +0.20% | 5.62x | STRONG 84/100 | HIGH 61/100 | Watch |
| 7 | APE/USD ⭐ | 0.05075 | 66.98 | +0.67% | 2.16x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 8 | DOT/USD | 0.5426 | 60.75 | -0.02% | 2.41x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | TIA/USD ⭐ | 0.2527 | 58.17 | +0.52% | 8.03x | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 10 | TAO/USD | 150.9132 | 54.82 | -0.37% | 1.27x | WEAK 37/100 | HIGH 61/100 | Watch |
| 11 | FIL/USD | 0.4036 | 47.38 | +0.07% | 6.88x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | MORPHO/USD ⭐ | 1.30909 | 40.22 | +0.09% | 0.85x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.102038 | 90.93 | +2.58% | 2.11x | 17751 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0927 | 79.24 | +0.22% | 1.04x | 6848 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 3 | APE/USD ⭐ | 0.05052 | 73.77 | +1.16% | 1.24x | 5283 | STRONG 72/100 | EXTREME 86/100 | Do nothing |
| 4 | ZAMA/USD ⭐ | 0.04213 | 73.23 | +0.84% | 5.50x | 2125 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 5 | AAVE/USD ⭐ | 94.4 | 69.19 | +0.51% | 4.60x | 7461 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TIA/USD ⭐ | 0.2527 | 59.29 | +1.00% | 2.52x | 2354 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 7 | ENA/USD ⭐ | 0.1015 | 58.94 | +0.49% | 2.51x | 5671 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 8 | MORPHO/USD ⭐ | 1.31151 | 54.08 | +1.08% | 1.16x | 2998 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CAP/USD, ZAMA/USD, FET/USD, AAVE/USD, ENA/USD, APE/USD, TIA/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
