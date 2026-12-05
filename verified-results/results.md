# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T12:35:34.530625+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47519923684
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f58159d311b1511e1bf17a7f8893013948a0014d (atomic ledger/results publication)
**Ledger generation:** 3125 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.36231 | 76.659 | 75.329 | +6.42% | -1.16% | 1.71x | 19.0 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | BILL/USD | 0.00341 | 72.104 | 70.403 | +7.23% | -1.50% | 1.92x | 14.6 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | VVV/USD | 22.354 | 69.184 | 71.639 | +3.40% | -1.53% | 1.52x | 14.3 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | XLM/USD | 0.104498 | 67.715 | 57.803 | +0.73% | -1.02% | 3.05x | 4.6 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 5 | TON/USD | 0.704 | 51.559 | 42.853 | +2.47% | -1.26% | 3.08x | 28.4 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.7072 | 49.373 | 41.138 | +2.61% | -1.35% | 4.68x | 28.3 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | CT/USD | 0.1318 | 47.936 | 59.764 | +6.20% | -0.75% | 0.19x | 30.5 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | SKY/USD | 0.04172 | 45.787 | 56.844 | +4.30% | -1.14% | 0.46x | 16.8 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | WEAK 23/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | PI/USD | 0.04605 | 41.119 | 33.438 | +1.16% | -0.45% | 2.00x | 10.9 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | MEGA/USD | 0.0344 | 12.495 | 27.704 | +0.32% | -1.38% | 0.17x | 11.6 | 2026-12-05T12:35:30.216802+00:00 | Not calibrated | WEAK 6/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 75.329 | 0.36231 | -1.16% | 1.71x |
| 2 | VVV/USD | 71.639 | 22.354 | -1.53% | 1.52x |
| 3 | BILL/USD | 70.403 | 0.00341 | -1.50% | 1.92x |
| 4 | CT/USD | 59.764 | 0.1318 | -0.75% | 0.19x |
| 5 | XLM/USD | 57.803 | 0.104498 | -1.02% | 3.05x |
| 6 | SKY/USD | 56.844 | 0.04172 | -1.14% | 0.46x |
| 7 | TON/USD | 42.853 | 0.704 | -1.26% | 3.08x |
| 8 | TRUMP/USD | 41.138 | 0.7072 | -1.35% | 4.68x |
| 9 | PI/USD | 33.438 | 0.04605 | -0.45% | 2.00x |
| 10 | MEGA/USD | 27.704 | 0.0344 | -1.38% | 0.17x |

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

- Persisted scans: 3125; predictions: 28493; observations: 1895221.
- Matured sampled outcomes across 1/6/24/48h: 78728; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47519923684 · **Generation:** 3125 · **Legacy run:** 47519923684
**Main quote time:** 2026-12-05T12:35:34.530625+00:00 · **Legacy report time:** 2026-12-05T12:36:05.775049+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD | 0.36231 | 76.66 | -1.16% | 1.71x | MODERATE 53/100 | VERY_HIGH 71/100 | Watch |
| 2 | BILL/USD | 0.00341 | 72.10 | -1.50% | 1.92x | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | VVV/USD | 22.354 | 69.18 | -1.53% | 1.52x | MODERATE 50/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | XLM/USD | 0.104498 | 67.72 | -1.02% | 3.05x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 5 | TON/USD | 0.704 | 51.56 | -1.26% | 3.08x | MODERATE 46/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | TRUMP/USD | 0.7072 | 49.37 | -1.35% | 4.68x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | CT/USD | 0.1318 | 47.94 | -0.75% | 0.19x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 8 | SKY/USD | 0.04172 | 45.79 | -1.14% | 0.46x | WEAK 23/100 | EXTREME 91/100 | Do nothing |
| 9 | PI/USD | 0.04605 | 41.12 | -0.45% | 2.00x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 10 | MEGA/USD | 0.0344 | 12.50 | -1.38% | 0.17x | WEAK 6/100 | EXTREME 98/100 | Do nothing |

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
