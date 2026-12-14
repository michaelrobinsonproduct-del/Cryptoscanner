# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T10:36:55.076500+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49266357875
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4243ff959cf1da101d37ec54a7941cec46889d34 (atomic ledger/results publication)
**Ledger generation:** 4099 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00738 | 71.142 | 76.726 | +9.17% | -0.40% | 0.64x | 13.6 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | TAO/USD | 151.017 | 64.942 | 55.956 | +1.85% | -1.20% | 14.86x | 3.5 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | UNI/USD | 4.003 | 58.499 | 43.674 | +1.19% | -0.04% | 2.77x | 6.5 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09523 | 58.393 | 53.440 | +2.45% | -0.09% | 1.54x | 8.4 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5608 | 49.920 | 36.374 | +0.81% | +0.04% | 2.34x | 3.6 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04798 | 49.548 | 42.924 | +1.63% | -0.17% | 1.75x | 2.1 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.9232 | 43.575 | 33.801 | +0.84% | -0.34% | 2.15x | 9.8 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 8 | BAT/USD | 0.05878 | 39.389 | 45.945 | +3.43% | -0.19% | 0.44x | 18.7 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | TIA/USD | 0.2412 | 38.614 | 45.727 | +2.51% | -0.33% | 0.45x | 8.3 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.277489 | 37.632 | 37.815 | +0.47% | +0.12% | 0.92x | 1.0 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02636 | 28.470 | 31.002 | +0.27% | +0.38% | 0.56x | 7.6 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | RENDER/USD | 1.063 | 28.371 | 30.823 | +0.47% | +0.09% | 0.71x | 9.4 | 2026-12-14T10:36:47.916681+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.726 | 0.00738 | -0.40% | 0.64x |
| 2 | TAO/USD | 55.956 | 151.017 | -1.20% | 14.86x |
| 3 | ALGO/USD | 53.440 | 0.09523 | -0.09% | 1.54x |
| 4 | BAT/USD | 45.945 | 0.05878 | -0.19% | 0.44x |
| 5 | TIA/USD | 45.727 | 0.2412 | -0.33% | 0.45x |
| 6 | UNI/USD | 43.674 | 4.003 | -0.04% | 2.77x |
| 7 | HBAR/USD | 42.924 | 0.04798 | -0.17% | 1.75x |
| 8 | TRX/USD | 37.815 | 0.277489 | +0.12% | 0.92x |
| 9 | DOT/USD | 36.374 | 0.5608 | +0.04% | 2.34x |
| 10 | PIEVERSE/USD | 33.801 | 4.9232 | -0.34% | 2.15x |
| 11 | XPL/USD | 31.002 | 0.02636 | +0.38% | 0.56x |
| 12 | RENDER/USD | 30.823 | 1.063 | +0.09% | 0.71x |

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

- Persisted scans: 4099; predictions: 39364; observations: 2479954.
- Matured sampled outcomes across 1/6/24/48h: 116715; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49266357875 · **Generation:** 4099 · **Legacy run:** 49266357875
**Main quote time:** 2026-12-14T10:36:55.076500+00:00 · **Legacy report time:** 2026-12-14T10:37:40.388767+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00738 | 71.14 | -0.40% | 0.64x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 2 | TAO/USD | 151.017 | 64.94 | -1.20% | 14.86x | MODERATE 62/100 | HIGH 65/100 | Do nothing |
| 3 | UNI/USD | 4.003 | 58.50 | -0.04% | 2.77x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.09523 | 58.39 | -0.09% | 1.54x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 5 | DOT/USD | 0.5608 | 49.92 | +0.04% | 2.34x | STRONG 70/100 | HIGH 60/100 | Watch |
| 6 | HBAR/USD | 0.04798 | 49.55 | -0.17% | 1.75x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 7 | PIEVERSE/USD | 4.9232 | 43.57 | -0.34% | 2.15x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 8 | BAT/USD | 0.05878 | 39.39 | -0.19% | 0.44x | WEAK 20/100 | EXTREME 94/100 | Do nothing |
| 9 | TIA/USD | 0.2412 | 38.61 | -0.33% | 0.45x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | TRX/USD | 0.277489 | 37.63 | +0.12% | 0.92x | WEAK 39/100 | HIGH 67/100 | Watch |
| 11 | XPL/USD | 0.02636 | 28.47 | +0.38% | 0.56x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 12 | RENDER/USD | 1.063 | 28.37 | +0.09% | 0.71x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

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
