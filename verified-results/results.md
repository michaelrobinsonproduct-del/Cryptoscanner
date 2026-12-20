# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T11:32:21.481181+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50618841846
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8cbbba7c857e1dd8c16498abd46930659b4bcdb (atomic ledger/results publication)
**Ledger generation:** 4777 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.757 | 82.093 | 69.280 | +4.14% | -0.44% | 6.41x | 22.2 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | BASED/USD | 0.06042 | 77.817 | 60.655 | +5.10% | +0.43% | 2.52x | 11.6 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.12245 | 76.520 | 63.420 | +8.02% | +2.40% | 1.11x | 33.5 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.11066 | 72.693 | 78.314 | +5.92% | -0.22% | 0.55x | 10.8 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.7899 | 60.681 | 55.553 | +5.41% | -0.26% | 1.64x | 32.4 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6374 | 51.401 | 54.649 | +6.16% | +0.09% | 0.63x | 40.8 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | WEAK 31/100 | EXTREME 97/100 | Do nothing | WATCH |
| 7 | PONS/USD | 0.1559 | 42.798 | 34.131 | +1.37% | -1.27% | 3.04x | 12.8 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.0393 | 36.866 | 42.575 | +0.74% | -0.28% | 0.57x | 2.5 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4877 | 34.283 | 39.906 | +1.72% | -0.21% | 0.55x | 16.8 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | EIGEN/USD | 0.0862 | 29.732 | 35.426 | +2.01% | +0.69% | 0.08x | 23.2 | 2026-12-20T11:32:15.011034+00:00 | Not calibrated | WEAK 35/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 78.314 | 0.11066 | -0.22% | 0.55x |
| 2 | VVV/USD | 69.280 | 29.757 | -0.44% | 6.41x |
| 3 | USELESS/USD | 63.420 | 0.12245 | +2.40% | 1.11x |
| 4 | BASED/USD | 60.655 | 0.06042 | +0.43% | 2.52x |
| 5 | PIEVERSE/USD | 55.553 | 3.7899 | -0.26% | 1.64x |
| 6 | PROS/USD | 54.649 | 0.6374 | +0.09% | 0.63x |
| 7 | NIGHT/USD | 42.575 | 0.0393 | -0.28% | 0.57x |
| 8 | PEARL/USD | 39.906 | 1.4877 | -0.21% | 0.55x |
| 9 | EIGEN/USD | 35.426 | 0.0862 | +0.69% | 0.08x |
| 10 | PONS/USD | 34.131 | 0.1559 | -1.27% | 3.04x |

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

- Persisted scans: 4777; predictions: 46974; observations: 2886477.
- Matured sampled outcomes across 1/6/24/48h: 138729; gap abstentions: 45671. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50618841846 · **Generation:** 4777 · **Legacy run:** 50618841846
**Main quote time:** 2026-12-20T11:32:21.481181+00:00 · **Legacy report time:** 2026-12-20T11:33:03.780112+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.757 | 82.09 | -0.44% | 6.41x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 2 | BASED/USD ⭐ | 0.06042 | 77.82 | +0.43% | 2.52x | STRONG 99/100 | VERY_HIGH 73/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.12245 | 76.52 | +2.40% | 1.11x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 4 | ALGO/USD | 0.11066 | 72.69 | -0.22% | 0.55x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 5 | PIEVERSE/USD | 3.7899 | 60.68 | -0.26% | 1.64x | WEAK 40/100 | VERY_HIGH 78/100 | Watch |
| 6 | PROS/USD | 0.6374 | 51.40 | +0.09% | 0.63x | WEAK 31/100 | EXTREME 97/100 | Do nothing |
| 7 | PONS/USD | 0.1559 | 42.80 | -1.27% | 3.04x | MODERATE 46/100 | VERY_HIGH 83/100 | Do nothing |
| 8 | NIGHT/USD | 0.0393 | 36.87 | -0.28% | 0.57x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4877 | 34.28 | -0.21% | 0.55x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 10 | EIGEN/USD | 0.0862 | 29.73 | +0.69% | 0.08x | WEAK 35/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.12226 | 80.74 | +2.40% | 1.11x | 4485 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 2 | BASED/USD ⭐ | 0.06042 | 61.62 | +0.43% | 2.52x | 695 | STRONG 86/100 | VERY_HIGH 79/100 | Watch |
| 3 | LINK/USD | 7.91288 | 46.91 | +0.37% | 2.54x | 3795 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BASED/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
