# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T22:15:49.975338+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47575263219
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5d437cd092bb34592b14be17fe0b0b8f66330dfa (atomic ledger/results publication)
**Ledger generation:** 3171 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.111631 | 96.742 | 99.731 | +7.60% | +0.72% | 0.34x | 0.5 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7539 | 95.939 | 77.808 | +9.39% | +0.63% | 3.53x | 6.6 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.07449 | 92.630 | 79.103 | +8.84% | -0.29% | 2.78x | 10.8 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEPE/USD | 2.995e-06 | 92.227 | 96.661 | +7.70% | -0.66% | 0.89x | 6.7 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.06869 | 92.140 | 92.093 | +6.41% | +0.63% | 0.69x | 5.8 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 23.672 | 88.575 | 95.563 | +9.50% | -0.70% | 0.65x | 8.9 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0889 | 85.047 | 81.487 | +4.59% | +0.45% | 1.13x | 11.3 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003486 | 84.027 | 71.453 | +9.62% | -0.49% | 5.48x | 11.5 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | PI/USD | 0.04797 | 79.583 | 64.270 | +5.38% | +0.06% | 4.87x | 8.3 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 10 | UNI/USD | 3.7879 | 73.347 | 64.592 | +1.86% | +0.13% | 1.81x | 6.9 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ATOM/USD | 0.9973 | 68.235 | 64.606 | +5.36% | +0.38% | 1.17x | 16.1 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | SKY/USD | 0.04429 | 67.775 | 74.338 | +10.72% | -0.16% | 0.42x | 11.3 | 2026-12-05T22:15:43.598429+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 99.731 | 0.111631 | +0.72% | 0.34x |
| 2 | PEPE/USD | 96.661 | 2.995e-06 | -0.66% | 0.89x |
| 3 | VVV/USD | 95.563 | 23.672 | -0.70% | 0.65x |
| 4 | CC/USD | 92.093 | 0.06869 | +0.63% | 0.69x |
| 5 | ENA/USD | 81.487 | 0.0889 | +0.45% | 1.13x |
| 6 | USELESS/USD | 79.103 | 0.07449 | -0.29% | 2.78x |
| 7 | TRUMP/USD | 77.808 | 0.7539 | +0.63% | 3.53x |
| 8 | SKY/USD | 74.338 | 0.04429 | -0.16% | 0.42x |
| 9 | BILL/USD | 71.453 | 0.003486 | -0.49% | 5.48x |
| 10 | ATOM/USD | 64.606 | 0.9973 | +0.38% | 1.17x |
| 11 | UNI/USD | 64.592 | 3.7879 | +0.13% | 1.81x |
| 12 | PI/USD | 64.270 | 0.04797 | +0.06% | 4.87x |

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

- Persisted scans: 3171; predictions: 29014; observations: 1923143.
- Matured sampled outcomes across 1/6/24/48h: 80776; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 434 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47575263219 · **Generation:** 3171 · **Legacy run:** 47575263219
**Main quote time:** 2026-12-05T22:15:49.975338+00:00 · **Legacy report time:** 2026-12-05T22:16:24.482307+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.111631 | 96.74 | +0.72% | 0.34x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7539 | 95.94 | +0.63% | 3.53x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | USELESS/USD | 0.07449 | 92.63 | -0.29% | 2.78x | STRONG 71/100 | HIGH 67/100 | Watch |
| 4 | PEPE/USD | 2.995e-06 | 92.23 | -0.66% | 0.89x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | CC/USD | 0.06869 | 92.14 | +0.63% | 0.69x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD | 23.672 | 88.57 | -0.70% | 0.65x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | ENA/USD ⭐ | 0.0889 | 85.05 | +0.45% | 1.13x | STRONG 83/100 | HIGH 68/100 | Watch |
| 8 | BILL/USD | 0.003486 | 84.03 | -0.49% | 5.48x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 9 | PI/USD ⭐ | 0.04797 | 79.58 | +0.06% | 4.87x | STRONG 95/100 | HIGH 67/100 | Watch |
| 10 | UNI/USD | 3.7879 | 73.35 | +0.13% | 1.81x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | ATOM/USD ⭐ | 0.9973 | 68.23 | +0.38% | 1.17x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 12 | SKY/USD | 0.04429 | 67.78 | -0.16% | 0.42x | WEAK 34/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.04994 | 95.11 | +1.38% | 1.75x | 36554 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.0889 | 86.88 | +0.45% | 1.13x | 10750 | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.7542 | 83.55 | +0.63% | 3.53x | 4879 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | PI/USD ⭐ | 0.04797 | 82.89 | +0.06% | 4.87x | 2351 | STRONG 96/100 | HIGH 67/100 | Watch |
| 5 | ATOM/USD ⭐ | 0.9965 | 74.92 | +0.38% | 1.17x | 5008 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TRUMP/USD, ENA/USD, PI/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
