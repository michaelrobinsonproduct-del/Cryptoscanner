# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T23:13:48.465028+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52634014403
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 170e0bb1c94cb9c6faf15bb9cde5f97fe615215d (atomic ledger/results publication)
**Ledger generation:** 5864 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 868.58 | 98.824 | 98.763 | +6.31% | +0.73% | 0.64x | 0.8 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1128 | 91.659 | 91.654 | +5.81% | +0.26% | 0.87x | 8.0 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2914 | 77.832 | 79.414 | +3.86% | +0.78% | 0.45x | 5.2 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05839 | 77.295 | 83.942 | +7.14% | -0.50% | 0.58x | 13.7 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1188 | 67.822 | 67.806 | +8.59% | +1.01% | 0.50x | 16.8 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TAO/USD | 178.6228 | 66.612 | 56.428 | +0.79% | +0.61% | 1.71x | 8.3 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003269 | 56.683 | 59.801 | +3.09% | +0.64% | 0.37x | 6.1 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.3982 | 55.066 | 55.764 | +2.96% | +0.66% | 0.60x | 4.3 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CC/USD | 0.08877 | 47.360 | 49.436 | +0.31% | -0.02% | 0.80x | 1.1 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XMR/USD | 395 | 43.519 | 43.986 | +0.46% | +0.50% | 0.71x | 6.8 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | STBL/USD | 0.013354 | 36.452 | 28.826 | +0.41% | +0.21% | 1.66x | 9.8 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286063 | 34.764 | 40.893 | +0.62% | +0.06% | 0.36x | 1.6 | 2026-12-29T23:13:39.614652+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.763 | 868.58 | +0.73% | 0.64x |
| 2 | ALGO/USD | 91.654 | 0.1128 | +0.26% | 0.87x |
| 3 | STRK/USD | 83.942 | 0.05839 | -0.50% | 0.58x |
| 4 | NEAR/USD | 79.414 | 2.2914 | +0.78% | 0.45x |
| 5 | WIF/USD | 67.806 | 0.1188 | +1.01% | 0.50x |
| 6 | PENGU/USD | 59.801 | 0.003269 | +0.64% | 0.37x |
| 7 | TAO/USD | 56.428 | 178.6228 | +0.61% | 1.71x |
| 8 | PEARL/USD | 55.764 | 1.3982 | +0.66% | 0.60x |
| 9 | CC/USD | 49.436 | 0.08877 | -0.02% | 0.80x |
| 10 | XMR/USD | 43.986 | 395 | +0.50% | 0.71x |
| 11 | TRX/USD | 40.893 | 0.286063 | +0.06% | 0.36x |
| 12 | STBL/USD | 28.826 | 0.013354 | +0.21% | 1.66x |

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

- Persisted scans: 5864; predictions: 56415; observations: 3541317.
- Matured sampled outcomes across 1/6/24/48h: 171872; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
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

**Writer:** 52634014403 · **Generation:** 5864 · **Legacy run:** 52634014403
**Main quote time:** 2026-12-29T23:13:48.465028+00:00 · **Legacy report time:** 2026-12-29T23:14:19.363200+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 868.58 | 98.82 | +0.73% | 0.64x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.1128 | 91.66 | +0.26% | 0.87x | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.2914 | 77.83 | +0.78% | 0.45x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD | 0.05839 | 77.29 | -0.50% | 0.58x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 5 | WIF/USD | 0.1188 | 67.82 | +1.01% | 0.50x | MODERATE 59/100 | EXTREME 88/100 | Do nothing |
| 6 | TAO/USD | 178.6228 | 66.61 | +0.61% | 1.71x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | PENGU/USD | 0.003269 | 56.68 | +0.64% | 0.37x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEARL/USD | 1.3982 | 55.07 | +0.66% | 0.60x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | CC/USD | 0.08877 | 47.36 | -0.02% | 0.80x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 10 | XMR/USD | 395 | 43.52 | +0.50% | 0.71x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | STBL/USD | 0.013354 | 36.45 | +0.21% | 1.66x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 12 | TRX/USD | 0.286063 | 34.76 | +0.06% | 0.36x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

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
