# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T15:25:27.499749+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47535539903
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6192eeb56720d3538cee504f866e367df66741ed (atomic ledger/results publication)
**Ledger generation:** 3138 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.114 | 107.682 | 94.370 | +6.92% | +2.10% | 1.28x | 11.3 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11664 | 103.016 | 90.998 | +10.80% | +2.86% | 0.77x | 18.0 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.37109 | 98.959 | 80.498 | +9.00% | +0.69% | 3.28x | 10.2 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | HBAR/USD | 0.04512 | 84.079 | 70.274 | +2.50% | +1.35% | 1.71x | 4.4 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XLM/USD | 0.106881 | 81.475 | 73.561 | +3.03% | +1.29% | 1.15x | 5.2 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CT/USD | 0.1347 | 76.739 | 65.592 | +8.54% | -0.07% | 2.15x | 22.3 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | TON/USD | 0.725 | 76.632 | 72.687 | +5.53% | +0.83% | 0.98x | 13.8 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEPE/USD | 2.831e-06 | 68.776 | 60.521 | +1.80% | +0.71% | 1.47x | 14.1 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0854 | 63.620 | 52.412 | +0.47% | +1.30% | 1.47x | 11.8 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.07256 | 57.013 | 61.543 | +6.02% | +1.00% | 0.05x | 41.5 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | WEAK 44/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.04118 | 49.552 | 51.469 | +2.95% | +0.22% | 0.70x | 9.7 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.7 | 45.806 | 36.495 | +1.57% | +0.94% | 1.46x | 21.5 | 2026-12-05T15:25:21.632292+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.370 | 23.114 | +2.10% | 1.28x |
| 2 | ALGO/USD | 90.998 | 0.11664 | +2.86% | 0.77x |
| 3 | ASTER/USD | 80.498 | 0.37109 | +0.69% | 3.28x |
| 4 | XLM/USD | 73.561 | 0.106881 | +1.29% | 1.15x |
| 5 | TON/USD | 72.687 | 0.725 | +0.83% | 0.98x |
| 6 | HBAR/USD | 70.274 | 0.04512 | +1.35% | 1.71x |
| 7 | CT/USD | 65.592 | 0.1347 | -0.07% | 2.15x |
| 8 | USELESS/USD | 61.543 | 0.07256 | +1.00% | 0.05x |
| 9 | PEPE/USD | 60.521 | 2.831e-06 | +0.71% | 1.47x |
| 10 | ENA/USD | 52.412 | 0.0854 | +1.30% | 1.47x |
| 11 | SKY/USD | 51.469 | 0.04118 | +0.22% | 0.70x |
| 12 | TRUMP/USD | 36.495 | 0.7 | +0.94% | 1.46x |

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

- Persisted scans: 3138; predictions: 28627; observations: 1903112.
- Matured sampled outcomes across 1/6/24/48h: 79313; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47535539903 · **Generation:** 3138 · **Legacy run:** 47535539903
**Main quote time:** 2026-12-05T15:25:27.499749+00:00 · **Legacy report time:** 2026-12-05T15:25:55.939453+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.114 | 107.68 | +2.10% | 1.28x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.11664 | 103.02 | +2.86% | 0.77x | STRONG 75/100 | HIGH 68/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.37109 | 98.96 | +0.69% | 3.28x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | HBAR/USD ⭐ | 0.04512 | 84.08 | +1.35% | 1.71x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XLM/USD ⭐ | 0.106881 | 81.48 | +1.29% | 1.15x | STRONG 86/100 | HIGH 62/100 | Watch |
| 6 | CT/USD | 0.1347 | 76.74 | -0.07% | 2.15x | MODERATE 58/100 | VERY_HIGH 78/100 | Watch |
| 7 | TON/USD | 0.725 | 76.63 | +0.83% | 0.98x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 8 | PEPE/USD ⭐ | 2.831e-06 | 68.78 | +0.71% | 1.47x | STRONG 84/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.0854 | 63.62 | +1.30% | 1.47x | STRONG 72/100 | HIGH 61/100 | Watch |
| 10 | USELESS/USD | 0.07256 | 57.01 | +1.00% | 0.05x | WEAK 44/100 | EXTREME 92/100 | Do nothing |
| 11 | SKY/USD | 0.04118 | 49.55 | +0.22% | 0.70x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 12 | TRUMP/USD ⭐ | 0.7 | 45.81 | +0.94% | 1.46x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.016 | 92.43 | +2.10% | 1.28x | 17813 | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | ASTER/USD ⭐ | 0.37109 | 86.44 | +0.69% | 3.28x | 8583 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.10692 | 81.04 | +1.29% | 1.15x | 33959 | STRONG 86/100 | HIGH 62/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04512 | 79.97 | +1.35% | 1.71x | 34256 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 2.829e-06 | 61.73 | +0.71% | 1.47x | 15672 | STRONG 81/100 | HIGH 61/100 | Watch |
| 6 | TRUMP/USD ⭐ | 0.7 | 49.88 | +0.94% | 1.46x | 5070 | STRONG 80/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD, ASTER/USD, HBAR/USD, XLM/USD, PEPE/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
