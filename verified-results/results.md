# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T23:55:51.189971+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52411578889
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4e42dececa5450779fb5f504032f298768104ae4 (atomic ledger/results publication)
**Ledger generation:** 5727 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003511 | 87.981 | 77.075 | +4.93% | -0.82% | 9.14x | 14.3 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10686 | 85.451 | 69.184 | +4.55% | +0.25% | 9.73x | 7.5 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 96.64 | 76.996 | 52.411 | +2.59% | +1.92% | 8.31x | 9.3 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 815.18 | 73.881 | 70.672 | +2.53% | -0.14% | 1.39x | 4.0 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 60.02 | 72.548 | 56.379 | +0.44% | +0.23% | 2.71x | 3.3 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TRUMP/USD | 0.7645 | 71.042 | 61.556 | +4.45% | +0.34% | 1.78x | 3.9 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | UNI/USD | 4.626 | 68.702 | 48.537 | +1.69% | +1.03% | 7.14x | 7.6 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04081 | 66.773 | 62.463 | +4.16% | +0.64% | 1.11x | 19.6 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.06823 | 66.085 | 60.915 | +3.99% | +0.09% | 1.47x | 8.8 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 10 | JTO/USD | 0.16876 | 51.084 | 48.774 | +4.33% | +0.94% | 0.76x | 24.9 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | AKT/USD | 0.3474 | 50.922 | 33.899 | +0.81% | +0.40% | 8.00x | 8.6 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 12 | QNT/USD | 118.46 | 45.479 | 48.284 | +1.94% | +0.35% | 0.55x | 5.9 | 2026-12-28T23:55:44.156536+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 77.075 | 0.003511 | -0.82% | 9.14x |
| 2 | ZEC/USD | 70.672 | 815.18 | -0.14% | 1.39x |
| 3 | ALGO/USD | 69.184 | 0.10686 | +0.25% | 9.73x |
| 4 | NIGHT/USD | 62.463 | 0.04081 | +0.64% | 1.11x |
| 5 | TRUMP/USD | 61.556 | 0.7645 | +0.34% | 1.78x |
| 6 | FARTCOIN/USD | 60.915 | 0.06823 | +0.09% | 1.47x |
| 7 | SOL/USD | 56.379 | 60.02 | +0.23% | 2.71x |
| 8 | AAVE/USD | 52.411 | 96.64 | +1.92% | 8.31x |
| 9 | JTO/USD | 48.774 | 0.16876 | +0.94% | 0.76x |
| 10 | UNI/USD | 48.537 | 4.626 | +1.03% | 7.14x |
| 11 | QNT/USD | 48.284 | 118.46 | +0.35% | 0.55x |
| 12 | AKT/USD | 33.899 | 0.3474 | +0.40% | 8.00x |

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

- Persisted scans: 5727; predictions: 54896; observations: 3458459.
- Matured sampled outcomes across 1/6/24/48h: 167518; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52411578889 · **Generation:** 5727 · **Legacy run:** 52411578889
**Main quote time:** 2026-12-28T23:55:51.189971+00:00 · **Legacy report time:** 2026-12-28T23:56:23.487522+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003511 | 87.98 | -0.82% | 9.14x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10686 | 85.45 | +0.25% | 9.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 96.64 | 77.00 | +1.92% | 8.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 815.18 | 73.88 | -0.14% | 1.39x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD ⭐ | 60.02 | 72.55 | +0.23% | 2.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TRUMP/USD ⭐ | 0.7645 | 71.04 | +0.34% | 1.78x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 7 | UNI/USD ⭐ | 4.626 | 68.70 | +1.03% | 7.14x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | NIGHT/USD ⭐ | 0.04081 | 66.77 | +0.64% | 1.11x | STRONG 73/100 | HIGH 68/100 | Watch |
| 9 | FARTCOIN/USD ⭐ | 0.06823 | 66.09 | +0.09% | 1.47x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | JTO/USD | 0.16876 | 51.08 | +0.94% | 0.76x | MODERATE 46/100 | EXTREME 86/100 | Do nothing |
| 11 | AKT/USD | 0.3474 | 50.92 | +0.40% | 8.00x | STRONG 80/100 | HIGH 60/100 | Watch |
| 12 | QNT/USD | 118.46 | 45.48 | +0.35% | 0.55x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10678 | 89.17 | +0.25% | 9.73x | 5789 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04091 | 85.48 | +0.64% | 1.11x | 28533 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | FARTCOIN/USD ⭐ | 0.06823 | 74.98 | +0.09% | 1.47x | 2458 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | AAVE/USD ⭐ | 96.71 | 73.11 | +1.92% | 8.31x | 4594 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.7652 | 70.94 | +0.34% | 1.78x | 2088 | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 6 | UNI/USD ⭐ | 4.617 | 61.49 | +1.03% | 7.14x | 4948 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 59.97 | 60.41 | +0.23% | 2.71x | 26427 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | PEARL/USD | 1.3607 | 50.24 | +0.23% | 1.01x | 12155 | MODERATE 60/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, AAVE/USD, SOL/USD, TRUMP/USD, UNI/USD, NIGHT/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
