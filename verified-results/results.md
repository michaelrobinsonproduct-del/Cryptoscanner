# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T03:15:03.649538+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47471658060
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 96c30cc30f2e66d83f8c9b1a89d8f38a16605bed (atomic ledger/results publication)
**Ledger generation:** 3075 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STABLE/USD | 0.02102 | 103.008 | 63.008 | +7.08% | +17.70% | 9.77x | 28.6 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | STRK/USD | 0.03565 | 93.269 | 91.566 | +11.09% | +1.63% | 0.36x | 16.9 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LTC/USD | 34.13 | 82.022 | 62.265 | +1.46% | +0.95% | 2.68x | 5.9 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.002225 | 73.558 | 48.170 | +1.04% | +2.08% | 6.84x | 18.0 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | UNI/USD | 3.7293 | 63.732 | 52.697 | +0.28% | +0.79% | 1.71x | 8.6 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2344 | 56.218 | 35.392 | +0.73% | +1.17% | 9.03x | 17.0 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TON/USD | 0.696 | 52.584 | 41.781 | +1.31% | +1.47% | 1.35x | 14.4 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7032 | 51.251 | 44.556 | +2.03% | +2.29% | 0.52x | 19.9 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ATOM/USD | 0.9519 | 39.114 | 30.454 | +0.56% | +1.34% | 1.20x | 14.8 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | SPX/USD | 0.2299 | 38.529 | 38.305 | +2.00% | +0.71% | 0.67x | 21.8 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | W/USD | 0.00693 | 37.485 | 36.647 | +1.14% | +0.95% | 0.61x | 10.1 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | PLUME/USD | 0.00844 | 30.098 | 26.226 | +0.96% | +1.32% | 0.73x | 23.8 | 2026-12-05T03:14:54.619816+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 91.566 | 0.03565 | +1.63% | 0.36x |
| 2 | STABLE/USD | 63.008 | 0.02102 | +17.70% | 9.77x |
| 3 | LTC/USD | 62.265 | 34.13 | +0.95% | 2.68x |
| 4 | UNI/USD | 52.697 | 3.7293 | +0.79% | 1.71x |
| 5 | PUMP/USD | 48.170 | 0.002225 | +2.08% | 6.84x |
| 6 | TRUMP/USD | 44.556 | 0.7032 | +2.29% | 0.52x |
| 7 | TON/USD | 41.781 | 0.696 | +1.47% | 1.35x |
| 8 | SPX/USD | 38.305 | 0.2299 | +0.71% | 0.67x |
| 9 | W/USD | 36.647 | 0.00693 | +0.95% | 0.61x |
| 10 | TIA/USD | 35.392 | 0.2344 | +1.17% | 9.03x |
| 11 | ATOM/USD | 30.454 | 0.9519 | +1.34% | 1.20x |
| 12 | PLUME/USD | 26.226 | 0.00844 | +1.32% | 0.73x |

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

- Persisted scans: 3075; predictions: 27899; observations: 1864911.
- Matured sampled outcomes across 1/6/24/48h: 77266; gap abstentions: 30857. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47471658060 · **Generation:** 3075 · **Legacy run:** 47471658060
**Main quote time:** 2026-12-05T03:15:03.649538+00:00 · **Legacy report time:** 2026-12-05T03:15:32.998607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02102 | 103.01 | +17.70% | 9.77x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 2 | STRK/USD | 0.03565 | 93.27 | +1.63% | 0.36x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 3 | LTC/USD ⭐ | 34.13 | 82.02 | +0.95% | 2.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.002225 | 73.56 | +2.08% | 6.84x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 5 | UNI/USD | 3.7293 | 63.73 | +0.79% | 1.71x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | TIA/USD ⭐ | 0.2344 | 56.22 | +1.17% | 9.03x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 7 | TON/USD ⭐ | 0.696 | 52.58 | +1.47% | 1.35x | STRONG 76/100 | HIGH 61/100 | Watch |
| 8 | TRUMP/USD | 0.7032 | 51.25 | +2.29% | 0.52x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 9 | ATOM/USD | 0.9519 | 39.11 | +1.34% | 1.20x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 10 | SPX/USD | 0.2299 | 38.53 | +0.71% | 0.67x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 11 | W/USD | 0.00693 | 37.49 | +0.95% | 0.61x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 12 | PLUME/USD | 0.00844 | 30.10 | +1.32% | 0.73x | WEAK 35/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.0209 | 87.36 | +9.34% | 12.90x | 5770 | STRONG 94/100 | EXTREME 92/100 | Do nothing |
| 2 | LTC/USD ⭐ | 34.08 | 65.63 | +0.56% | 3.25x | 27143 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | BAT/USD | 0.05943 | 60.06 | +1.60% | 15.62x | 3251 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.002225 | 57.99 | +1.18% | 10.87x | 9174 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 5 | TIA/USD ⭐ | 0.2358 | 53.71 | +0.81% | 7.91x | 9206 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 6 | TON/USD ⭐ | 0.696 | 46.39 | +0.43% | 1.37x | 6843 | STRONG 73/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STABLE/USD, LTC/USD, PUMP/USD, TIA/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
