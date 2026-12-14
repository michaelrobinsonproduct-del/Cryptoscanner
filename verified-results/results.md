# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T16:32:10.161025+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49335405631
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4a32525cc1c6cb5e929c02a66b3184c56aed89f (atomic ledger/results publication)
**Ledger generation:** 4132 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 154.5959 | 74.329 | 81.964 | +4.27% | -0.61% | 0.54x | 5.8 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | MON/USD | 0.00743 | 70.567 | 78.975 | +9.91% | -1.32% | 0.82x | 13.4 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 62.72 | 67.732 | 68.670 | +2.07% | +0.29% | 0.76x | 1.6 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | BASED/USD | 0.04393 | 60.235 | 67.737 | +8.10% | -0.09% | 0.30x | 15.9 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7745 | 58.987 | 65.823 | +5.70% | -0.50% | 0.57x | 16.8 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.09375 | 52.279 | 43.172 | +0.86% | -0.99% | 2.41x | 8.5 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278246 | 49.446 | 41.008 | +0.74% | -0.29% | 1.99x | 1.5 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.33295 | 45.333 | 37.048 | +1.71% | -1.34% | 3.69x | 12.1 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 9 | ATOM/USD | 0.9877 | 37.709 | 36.193 | +1.18% | -0.06% | 1.18x | 6.1 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07133 | 35.330 | 43.396 | +1.71% | -0.10% | 0.24x | 5.6 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.02666 | 34.782 | 39.989 | +1.41% | -0.64% | 0.80x | 7.5 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.9686 | 30.794 | 41.971 | +0.32% | -0.90% | 0.33x | 1.3 | 2026-12-14T16:32:00.661050+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 81.964 | 154.5959 | -0.61% | 0.54x |
| 2 | MON/USD | 78.975 | 0.00743 | -1.32% | 0.82x |
| 3 | HYPE/USD | 68.670 | 62.72 | +0.29% | 0.76x |
| 4 | BASED/USD | 67.737 | 0.04393 | -0.09% | 0.30x |
| 5 | TRUMP/USD | 65.823 | 0.7745 | -0.50% | 0.57x |
| 6 | CC/USD | 43.396 | 0.07133 | -0.10% | 0.24x |
| 7 | ALGO/USD | 43.172 | 0.09375 | -0.99% | 2.41x |
| 8 | UNI/USD | 41.971 | 3.9686 | -0.90% | 0.33x |
| 9 | TRX/USD | 41.008 | 0.278246 | -0.29% | 1.99x |
| 10 | XPL/USD | 39.989 | 0.02666 | -0.64% | 0.80x |
| 11 | MORPHO/USD | 37.048 | 1.33295 | -1.34% | 3.69x |
| 12 | ATOM/USD | 36.193 | 0.9877 | -0.06% | 1.18x |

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

- Persisted scans: 4132; predictions: 39756; observations: 2499819.
- Matured sampled outcomes across 1/6/24/48h: 118011; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49335405631 · **Generation:** 4132 · **Legacy run:** 49335405631
**Main quote time:** 2026-12-14T16:32:10.161025+00:00 · **Legacy report time:** 2026-12-14T16:32:34.301304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 154.5959 | 74.33 | -0.61% | 0.54x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 2 | MON/USD | 0.00743 | 70.57 | -1.32% | 0.82x | WEAK 35/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | HYPE/USD | 62.72 | 67.73 | +0.29% | 0.76x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | BASED/USD | 0.04393 | 60.24 | -0.09% | 0.30x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 5 | TRUMP/USD | 0.7745 | 58.99 | -0.50% | 0.57x | WEAK 29/100 | EXTREME 87/100 | Do nothing |
| 6 | ALGO/USD | 0.09375 | 52.28 | -0.99% | 2.41x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.278246 | 49.45 | -0.29% | 1.99x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 8 | MORPHO/USD | 1.33295 | 45.33 | -1.34% | 3.69x | MODERATE 48/100 | VERY_HIGH 83/100 | Do nothing |
| 9 | ATOM/USD | 0.9877 | 37.71 | -0.06% | 1.18x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | CC/USD | 0.07133 | 35.33 | -0.10% | 0.24x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | XPL/USD | 0.02666 | 34.78 | -0.64% | 0.80x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | UNI/USD | 3.9686 | 30.79 | -0.90% | 0.33x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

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
