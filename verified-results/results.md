# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T13:35:24.979837+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47525281375
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fabb62b8c96c01daf93af775c6452524008f90bf (atomic ledger/results publication)
**Ledger generation:** 3130 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.36222 | 88.694 | 78.317 | +6.39% | +1.52% | 1.28x | 13.0 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 22.132 | 72.377 | 65.266 | +2.37% | +1.32% | 1.05x | 12.7 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CT/USD | 0.1315 | 59.932 | 61.898 | +5.96% | +0.54% | 0.54x | 22.8 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | TON/USD | 0.707 | 50.745 | 53.421 | +2.91% | +0.86% | 0.30x | 14.2 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | MEGA/USD | 0.03451 | 46.121 | 27.031 | +0.64% | +0.82% | 4.54x | 17.5 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003343 | 45.926 | 47.585 | +5.13% | +0.21% | 0.73x | 41.9 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | WEAK 38/100 | EXTREME 97/100 | Do nothing | WATCH |
| 7 | SKY/USD | 0.04061 | 40.150 | 41.162 | +1.52% | +1.39% | 0.20x | 9.9 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.6927 | 38.813 | 30.839 | +0.51% | +0.07% | 1.76x | 18.8 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PI/USD | 0.04601 | 37.077 | 32.844 | +1.08% | +1.01% | 0.92x | 10.9 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.06919 | 35.701 | 27.324 | +1.10% | +1.94% | 0.87x | 39.2 | 2026-12-05T13:35:19.829297+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 78.317 | 0.36222 | +1.52% | 1.28x |
| 2 | VVV/USD | 65.266 | 22.132 | +1.32% | 1.05x |
| 3 | CT/USD | 61.898 | 0.1315 | +0.54% | 0.54x |
| 4 | TON/USD | 53.421 | 0.707 | +0.86% | 0.30x |
| 5 | BILL/USD | 47.585 | 0.003343 | +0.21% | 0.73x |
| 6 | SKY/USD | 41.162 | 0.04061 | +1.39% | 0.20x |
| 7 | PI/USD | 32.844 | 0.04601 | +1.01% | 0.92x |
| 8 | TRUMP/USD | 30.839 | 0.6927 | +0.07% | 1.76x |
| 9 | USELESS/USD | 27.324 | 0.06919 | +1.94% | 0.87x |
| 10 | MEGA/USD | 27.031 | 0.03451 | +0.82% | 4.54x |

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

- Persisted scans: 3130; predictions: 28531; observations: 1898256.
- Matured sampled outcomes across 1/6/24/48h: 78916; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47525281375 · **Generation:** 3130 · **Legacy run:** 47525281375
**Main quote time:** 2026-12-05T13:35:24.979837+00:00 · **Legacy report time:** 2026-12-05T13:35:54.827851+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.36222 | 88.69 | +1.52% | 1.28x | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 22.132 | 72.38 | +1.32% | 1.05x | STRONG 76/100 | HIGH 68/100 | Watch |
| 3 | CT/USD | 0.1315 | 59.93 | +0.54% | 0.54x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 4 | TON/USD | 0.707 | 50.75 | +0.86% | 0.30x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | MEGA/USD ⭐ | 0.03451 | 46.12 | +0.82% | 4.54x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 6 | BILL/USD | 0.003343 | 45.93 | +0.21% | 0.73x | WEAK 38/100 | EXTREME 97/100 | Do nothing |
| 7 | SKY/USD | 0.04061 | 40.15 | +1.39% | 0.20x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 8 | TRUMP/USD ⭐ | 0.6927 | 38.81 | +0.07% | 1.76x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | PI/USD | 0.04601 | 37.08 | +1.01% | 0.92x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |
| 10 | USELESS/USD | 0.06919 | 35.70 | +1.94% | 0.87x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.36222 | 81.71 | +1.52% | 1.28x | 8666 | STRONG 81/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 22.193 | 80.80 | +1.32% | 1.05x | 15928 | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.6927 | 35.35 | +0.07% | 1.76x | 5409 | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 4 | MEGA/USD ⭐ | 0.03451 | 34.33 | +0.82% | 4.54x | 1849 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ASTER/USD, VVV/USD, MEGA/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
