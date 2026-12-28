# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T21:27:19.118146+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52388698907
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9fb4bdbc763eff85e3f8d3417856c7d27a50803a (atomic ledger/results publication)
**Ledger generation:** 5712 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003493 | 95.599 | 71.873 | +4.39% | +1.75% | 14.68x | 11.5 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00932 | 76.849 | 76.969 | +6.15% | +0.43% | 0.77x | 10.7 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.105 | 66.091 | 58.713 | +2.73% | -0.26% | 1.87x | 7.6 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 811.23 | 65.435 | 66.444 | +2.03% | +0.10% | 0.85x | 5.5 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03994 | 60.852 | 54.974 | +1.94% | +0.58% | 1.30x | 2.5 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7539 | 57.428 | 51.538 | +3.01% | +0.61% | 1.28x | 4.0 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.3722 | 47.632 | 48.452 | +2.09% | -0.88% | 1.36x | 4.4 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.71878 | 42.820 | 41.931 | +0.82% | +0.20% | 0.99x | 14.6 | 2026-12-28T21:27:12.666735+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.969 | 0.00932 | +0.43% | 0.77x |
| 2 | PUMP/USD | 71.873 | 0.003493 | +1.75% | 14.68x |
| 3 | ZEC/USD | 66.444 | 811.23 | +0.10% | 0.85x |
| 4 | ALGO/USD | 58.713 | 0.105 | -0.26% | 1.87x |
| 5 | NIGHT/USD | 54.974 | 0.03994 | +0.58% | 1.30x |
| 6 | TRUMP/USD | 51.538 | 0.7539 | +0.61% | 1.28x |
| 7 | PEARL/USD | 48.452 | 1.3722 | -0.88% | 1.36x |
| 8 | DGAI/USD | 41.931 | 0.71878 | +0.20% | 0.99x |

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

- Persisted scans: 5712; predictions: 54731; observations: 3449388.
- Matured sampled outcomes across 1/6/24/48h: 167158; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52388698907 · **Generation:** 5712 · **Legacy run:** 52388698907
**Main quote time:** 2026-12-28T21:27:19.118146+00:00 · **Legacy report time:** 2026-12-28T21:27:50.789191+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003493 | 95.60 | +1.75% | 14.68x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD | 0.00932 | 76.85 | +0.43% | 0.77x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.105 | 66.09 | -0.26% | 1.87x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 811.23 | 65.43 | +0.10% | 0.85x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03994 | 60.85 | +0.58% | 1.30x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | TRUMP/USD ⭐ | 0.7539 | 57.43 | +0.61% | 1.28x | STRONG 74/100 | HIGH 60/100 | Watch |
| 7 | PEARL/USD | 1.3722 | 47.63 | -0.88% | 1.36x | WEAK 44/100 | HIGH 66/100 | Watch |
| 8 | DGAI/USD | 0.71878 | 42.82 | +0.20% | 0.99x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003493 | 96.88 | +1.75% | 14.68x | 6845 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03987 | 63.62 | +0.58% | 1.30x | 28251 | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.7551 | 56.78 | +0.61% | 1.28x | 1713 | MODERATE 68/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PUMP/USD, NIGHT/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
