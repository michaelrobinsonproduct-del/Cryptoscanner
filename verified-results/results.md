# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T03:28:10.366293+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49204529642
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 552776a4b3cd0314f849a12afdcea2a0a5f22162 (atomic ledger/results publication)
**Ledger generation:** 4066 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5147 | 66.297 | 54.416 | +0.34% | -0.62% | 3.04x | 6.0 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09439 | 59.524 | 47.208 | +1.55% | -0.54% | 5.67x | 12.7 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0384 | 58.215 | 43.345 | +0.95% | -0.03% | 3.39x | 5.2 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.637e-06 | 51.214 | 39.899 | +0.50% | -0.74% | 2.79x | 2.7 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 40.23 | 50.367 | 54.767 | +0.52% | -0.27% | 0.70x | 2.5 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | MON/USD | 0.00693 | 49.862 | 44.717 | +2.51% | -0.29% | 1.66x | 14.4 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | STRK/USD | 0.04 | 47.194 | 53.848 | +4.14% | -2.97% | 1.82x | 20.0 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07161 | 45.320 | 44.963 | +2.11% | -0.83% | 1.45x | 7.0 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0018 | 41.251 | 49.405 | +1.16% | -0.21% | 0.29x | 3.5 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.02685 | 39.220 | 45.739 | +2.13% | +0.37% | 0.16x | 3.7 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2423 | 36.433 | 47.735 | +2.97% | -0.33% | 0.03x | 8.3 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5668 | 34.889 | 44.648 | +1.89% | -0.33% | 0.19x | 1.8 | 2026-12-14T03:28:02.003946+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 54.767 | 40.23 | -0.27% | 0.70x |
| 2 | NEAR/USD | 54.416 | 2.5147 | -0.62% | 3.04x |
| 3 | STRK/USD | 53.848 | 0.04 | -2.97% | 1.82x |
| 4 | UNI/USD | 49.405 | 4.0018 | -0.21% | 0.29x |
| 5 | TIA/USD | 47.735 | 0.2423 | -0.33% | 0.03x |
| 6 | ALGO/USD | 47.208 | 0.09439 | -0.54% | 5.67x |
| 7 | XPL/USD | 45.739 | 0.02685 | +0.37% | 0.16x |
| 8 | CC/USD | 44.963 | 0.07161 | -0.83% | 1.45x |
| 9 | MON/USD | 44.717 | 0.00693 | -0.29% | 1.66x |
| 10 | DOT/USD | 44.648 | 0.5668 | -0.33% | 0.19x |
| 11 | NIGHT/USD | 43.345 | 0.0384 | -0.03% | 3.39x |
| 12 | PEPE/USD | 39.899 | 3.637e-06 | -0.74% | 2.79x |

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

- Persisted scans: 4066; predictions: 38990; observations: 2460088.
- Matured sampled outcomes across 1/6/24/48h: 115332; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49204529642 · **Generation:** 4066 · **Legacy run:** 49204529642
**Main quote time:** 2026-12-14T03:28:10.366293+00:00 · **Legacy report time:** 2026-12-14T03:29:06.310704+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5147 | 66.30 | -0.62% | 3.04x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.09439 | 59.52 | -0.54% | 5.67x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 3 | NIGHT/USD | 0.0384 | 58.22 | -0.03% | 3.39x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.637e-06 | 51.21 | -0.74% | 2.79x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 40.23 | 50.37 | -0.27% | 0.70x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | MON/USD | 0.00693 | 49.86 | -0.29% | 1.66x | WEAK 40/100 | VERY_HIGH 72/100 | Watch |
| 7 | STRK/USD | 0.04 | 47.19 | -2.97% | 1.82x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | CC/USD | 0.07161 | 45.32 | -0.83% | 1.45x | WEAK 43/100 | HIGH 66/100 | Watch |
| 9 | UNI/USD | 4.0018 | 41.25 | -0.21% | 0.29x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XPL/USD | 0.02685 | 39.22 | +0.37% | 0.16x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 11 | TIA/USD | 0.2423 | 36.43 | -0.33% | 0.03x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 12 | DOT/USD | 0.5668 | 34.89 | -0.33% | 0.19x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
