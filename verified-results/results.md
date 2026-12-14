# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T16:42:05.682241+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49337609000
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72e145fc4e8d514a6c0dc349a9c51cd86bc7eefb (atomic ledger/results publication)
**Ledger generation:** 4133 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00743 | 78.941 | 79.013 | +9.91% | +0.54% | 0.72x | 13.5 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TAO/USD | 153.8232 | 70.820 | 78.956 | +3.74% | -0.92% | 0.65x | 4.5 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7732 | 61.562 | 69.065 | +5.53% | -0.31% | 0.40x | 7.8 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.38 | 60.869 | 63.990 | +1.51% | -0.54% | 0.96x | 3.2 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09384 | 58.128 | 42.648 | +0.96% | +0.10% | 2.89x | 10.7 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.976 | 57.766 | 42.676 | +1.92% | +0.02% | 4.85x | 7.9 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SAPIEN/USD | 0.03996 | 52.342 | 61.955 | +11.09% | -2.40% | 1.24x | 30.1 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 26/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | BASED/USD | 0.04359 | 49.308 | 61.872 | +7.26% | -0.98% | 0.23x | 27.7 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 20/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | MORPHO/USD | 1.3299 | 47.495 | 36.785 | +1.48% | -0.86% | 12.21x | 9.4 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | ATOM/USD | 0.9894 | 46.503 | 34.910 | +1.35% | -0.04% | 2.18x | 11.1 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | TRX/USD | 0.27789 | 35.347 | 40.785 | +0.61% | -0.27% | 0.59x | 0.2 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07109 | 30.771 | 43.095 | +1.37% | -0.71% | 0.12x | 1.4 | 2026-12-14T16:41:57.082492+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.013 | 0.00743 | +0.54% | 0.72x |
| 2 | TAO/USD | 78.956 | 153.8232 | -0.92% | 0.65x |
| 3 | TRUMP/USD | 69.065 | 0.7732 | -0.31% | 0.40x |
| 4 | HYPE/USD | 63.990 | 62.38 | -0.54% | 0.96x |
| 5 | SAPIEN/USD | 61.955 | 0.03996 | -2.40% | 1.24x |
| 6 | BASED/USD | 61.872 | 0.04359 | -0.98% | 0.23x |
| 7 | CC/USD | 43.095 | 0.07109 | -0.71% | 0.12x |
| 8 | PIEVERSE/USD | 42.676 | 4.976 | +0.02% | 4.85x |
| 9 | ALGO/USD | 42.648 | 0.09384 | +0.10% | 2.89x |
| 10 | TRX/USD | 40.785 | 0.27789 | -0.27% | 0.59x |
| 11 | MORPHO/USD | 36.785 | 1.3299 | -0.86% | 12.21x |
| 12 | ATOM/USD | 34.910 | 0.9894 | -0.04% | 2.18x |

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

- Persisted scans: 4133; predictions: 39768; observations: 2500421.
- Matured sampled outcomes across 1/6/24/48h: 118057; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49337609000 · **Generation:** 4133 · **Legacy run:** 49337609000
**Main quote time:** 2026-12-14T16:42:05.682241+00:00 · **Legacy report time:** 2026-12-14T16:42:29.987279+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00743 | 78.94 | +0.54% | 0.72x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 2 | TAO/USD | 153.8232 | 70.82 | -0.92% | 0.65x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUMP/USD | 0.7732 | 61.56 | -0.31% | 0.40x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 4 | HYPE/USD | 62.38 | 60.87 | -0.54% | 0.96x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD | 0.09384 | 58.13 | +0.10% | 2.89x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | PIEVERSE/USD | 4.976 | 57.77 | +0.02% | 4.85x | STRONG 74/100 | HIGH 60/100 | Watch |
| 7 | SAPIEN/USD | 0.03996 | 52.34 | -2.40% | 1.24x | WEAK 26/100 | EXTREME 89/100 | Do nothing |
| 8 | BASED/USD | 0.04359 | 49.31 | -0.98% | 0.23x | WEAK 20/100 | EXTREME 100/100 | Do nothing |
| 9 | MORPHO/USD | 1.3299 | 47.49 | -0.86% | 12.21x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 10 | ATOM/USD | 0.9894 | 46.50 | -0.04% | 2.18x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 11 | TRX/USD | 0.27789 | 35.35 | -0.27% | 0.59x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | CC/USD | 0.07109 | 30.77 | -0.71% | 0.12x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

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
