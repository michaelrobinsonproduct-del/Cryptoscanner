# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T21:53:06.839809+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52621168112
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b7190e507ddddb41f692b447f0c94f0f2a3f8139 (atomic ledger/results publication)
**Ledger generation:** 5856 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 858.53 | 95.037 | 90.497 | +5.08% | -0.21% | 1.56x | 0.1 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11464 | 94.532 | 94.756 | +7.53% | +0.58% | 0.69x | 10.5 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05868 | 82.940 | 84.285 | +7.67% | +0.50% | 0.62x | 13.7 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CAP/USD | 0.103765 | 74.289 | 58.937 | +3.99% | +0.07% | 3.91x | 3.9 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.02129 | 68.603 | 67.799 | +10.77% | +0.57% | 0.80x | 23.5 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | BASED/USD | 0.06211 | 59.095 | 66.676 | +11.45% | -1.29% | 0.89x | 20.9 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | WEAK 25/100 | EXTREME 89/100 | Do nothing | WATCH |
| 7 | PENGU/USD | 0.003223 | 55.610 | 49.195 | +1.64% | +1.13% | 1.08x | 6.2 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRX/USD | 0.286182 | 55.583 | 40.995 | +0.67% | -0.08% | 3.00x | 2.1 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZAMA/USD | 0.03026 | 54.659 | 58.342 | +4.56% | +0.40% | 0.43x | 9.9 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.3992 | 51.067 | 54.619 | +3.03% | -1.45% | 1.37x | 7.1 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 46/100 | HIGH 65/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1209 | 50.200 | 46.457 | +2.81% | +1.27% | 0.74x | 8.3 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | AKT/USD | 0.3497 | 32.251 | 26.463 | +0.34% | -0.20% | 1.68x | 14.3 | 2026-12-29T21:53:00.135953+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.756 | 0.11464 | +0.58% | 0.69x |
| 2 | ZEC/USD | 90.497 | 858.53 | -0.21% | 1.56x |
| 3 | STRK/USD | 84.285 | 0.05868 | +0.50% | 0.62x |
| 4 | FIGHT/USD | 67.799 | 0.02129 | +0.57% | 0.80x |
| 5 | BASED/USD | 66.676 | 0.06211 | -1.29% | 0.89x |
| 6 | CAP/USD | 58.937 | 0.103765 | +0.07% | 3.91x |
| 7 | ZAMA/USD | 58.342 | 0.03026 | +0.40% | 0.43x |
| 8 | PEARL/USD | 54.619 | 1.3992 | -1.45% | 1.37x |
| 9 | PENGU/USD | 49.195 | 0.003223 | +1.13% | 1.08x |
| 10 | PONS/USD | 46.457 | 0.1209 | +1.27% | 0.74x |
| 11 | TRX/USD | 40.995 | 0.286182 | -0.08% | 3.00x |
| 12 | AKT/USD | 26.463 | 0.3497 | -0.20% | 1.68x |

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

- Persisted scans: 5856; predictions: 56335; observations: 3536481.
- Matured sampled outcomes across 1/6/24/48h: 171542; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52621168112 · **Generation:** 5856 · **Legacy run:** 52621168112
**Main quote time:** 2026-12-29T21:53:06.839809+00:00 · **Legacy report time:** 2026-12-29T21:53:50.475093+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 858.53 | 95.04 | -0.21% | 1.56x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.11464 | 94.53 | +0.58% | 0.69x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.05868 | 82.94 | +0.50% | 0.62x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | CAP/USD ⭐ | 0.103765 | 74.29 | +0.07% | 3.91x | STRONG 92/100 | HIGH 60/100 | Watch |
| 5 | FIGHT/USD | 0.02129 | 68.60 | +0.57% | 0.80x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 6 | BASED/USD | 0.06211 | 59.09 | -1.29% | 0.89x | WEAK 25/100 | EXTREME 89/100 | Do nothing |
| 7 | PENGU/USD | 0.003223 | 55.61 | +1.13% | 1.08x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | TRX/USD | 0.286182 | 55.58 | -0.08% | 3.00x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | ZAMA/USD | 0.03026 | 54.66 | +0.40% | 0.43x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 10 | PEARL/USD | 1.3992 | 51.07 | -1.45% | 1.37x | MODERATE 46/100 | HIGH 65/100 | Do nothing |
| 11 | PONS/USD | 0.1209 | 50.20 | +1.27% | 0.74x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 12 | AKT/USD | 0.3497 | 32.25 | -0.20% | 1.68x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.103765 | 92.12 | +0.07% | 3.91x | 4873 | STRONG 100/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
