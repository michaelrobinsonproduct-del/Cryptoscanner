# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T16:25:22.509337+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47541345229
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 302c2abe26d22d4bbfb60480ab7fdfc224bf18c0 (atomic ledger/results publication)
**Ledger generation:** 3143 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.37154 | 86.114 | 78.780 | +9.13% | +0.10% | 1.68x | 14.0 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 22.402 | 79.159 | 69.626 | +3.62% | -0.14% | 2.02x | 21.5 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | CT/USD | 0.136 | 77.088 | 58.381 | +9.59% | +0.74% | 2.63x | 36.8 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | TON/USD | 0.727 | 75.765 | 75.122 | +5.82% | +0.83% | 0.65x | 13.8 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.10506 | 59.977 | 62.322 | +1.27% | -0.09% | 0.81x | 3.1 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04445 | 54.518 | 57.332 | +0.98% | +0.52% | 0.46x | 9.0 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04095 | 53.127 | 46.175 | +2.38% | +0.56% | 1.41x | 12.2 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 8 | MEGA/USD | 0.03551 | 47.622 | 47.781 | +3.56% | +0.88% | 0.54x | 17.0 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | USELESS/USD | 0.07004 | 40.082 | 39.477 | +2.34% | -0.11% | 1.12x | 32.9 | 2026-12-05T16:25:15.775821+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 78.780 | 0.37154 | +0.10% | 1.68x |
| 2 | TON/USD | 75.122 | 0.727 | +0.83% | 0.65x |
| 3 | VVV/USD | 69.626 | 22.402 | -0.14% | 2.02x |
| 4 | XLM/USD | 62.322 | 0.10506 | -0.09% | 0.81x |
| 5 | CT/USD | 58.381 | 0.136 | +0.74% | 2.63x |
| 6 | HBAR/USD | 57.332 | 0.04445 | +0.52% | 0.46x |
| 7 | MEGA/USD | 47.781 | 0.03551 | +0.88% | 0.54x |
| 8 | SKY/USD | 46.175 | 0.04095 | +0.56% | 1.41x |
| 9 | USELESS/USD | 39.477 | 0.07004 | -0.11% | 1.12x |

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

- Persisted scans: 3143; predictions: 28681; observations: 1906147.
- Matured sampled outcomes across 1/6/24/48h: 79517; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 422 (sampled only; not a success-rate estimate).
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

**Writer:** 47541345229 · **Generation:** 3143 · **Legacy run:** 47541345229
**Main quote time:** 2026-12-05T16:25:22.509337+00:00 · **Legacy report time:** 2026-12-05T16:25:52.614243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.37154 | 86.11 | +0.10% | 1.68x | STRONG 83/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 22.402 | 79.16 | -0.14% | 2.02x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 3 | CT/USD ⭐ | 0.136 | 77.09 | +0.74% | 2.63x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 4 | TON/USD | 0.727 | 75.77 | +0.83% | 0.65x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD | 0.10506 | 59.98 | -0.09% | 0.81x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | HBAR/USD | 0.04445 | 54.52 | +0.52% | 0.46x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | SKY/USD ⭐ | 0.04095 | 53.13 | +0.56% | 1.41x | STRONG 77/100 | HIGH 66/100 | Watch |
| 8 | MEGA/USD | 0.03551 | 47.62 | +0.88% | 0.54x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 9 | USELESS/USD | 0.07004 | 40.08 | -0.11% | 1.12x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1362 | 79.68 | +0.74% | 2.63x | 2626 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 2 | ASTER/USD ⭐ | 0.37154 | 79.50 | +0.10% | 1.68x | 8651 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04095 | 57.24 | +0.56% | 1.41x | 7044 | STRONG 79/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ASTER/USD, CT/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
