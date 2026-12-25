# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T17:41:26.473273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51822711188
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5318377c231c6e147e0fc0f1f05c51f5dd2ecb98 (atomic ledger/results publication)
**Ledger generation:** 5398 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70375 | 75.286 | 77.701 | +6.92% | -0.40% | 0.96x | 22.1 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | XMR/USD | 393.95 | 70.515 | 72.712 | +2.55% | +0.26% | 0.65x | 0.3 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03778 | 61.591 | 65.351 | +4.05% | -0.21% | 0.73x | 2.6 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CC/USD | 0.08569 | 61.411 | 65.360 | +3.87% | -0.09% | 0.65x | 1.2 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1568.65 | 60.026 | 58.665 | +0.53% | -0.14% | 1.21x | 0.1 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.458 | 56.838 | 40.729 | +0.86% | +0.44% | 2.39x | 4.1 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 49348.7 | 54.148 | 57.348 | +0.34% | -0.24% | 0.80x | 0.0 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.104181 | 47.414 | 67.212 | +8.69% | -3.41% | 0.72x | 31.5 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 19/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | RIVER/USD | 1.2893 | 43.297 | 31.457 | +0.73% | -0.63% | 3.20x | 10.9 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | BNB/USD | 464.72 | 33.819 | 36.363 | +0.28% | -0.14% | 0.82x | 2.2 | 2026-12-25T17:41:19.846941+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 77.701 | 0.70375 | -0.40% | 0.96x |
| 2 | XMR/USD | 72.712 | 393.95 | +0.26% | 0.65x |
| 3 | CAP/USD | 67.212 | 0.104181 | -3.41% | 0.72x |
| 4 | CC/USD | 65.360 | 0.08569 | -0.09% | 0.65x |
| 5 | NIGHT/USD | 65.351 | 0.03778 | -0.21% | 0.73x |
| 6 | ETH/USD | 58.665 | 1568.65 | -0.14% | 1.21x |
| 7 | XBT/USD | 57.348 | 49348.7 | -0.24% | 0.80x |
| 8 | PEARL/USD | 40.729 | 1.458 | +0.44% | 2.39x |
| 9 | BNB/USD | 36.363 | 464.72 | -0.14% | 0.82x |
| 10 | RIVER/USD | 31.457 | 1.2893 | -0.63% | 3.20x |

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

- Persisted scans: 5398; predictions: 52460; observations: 3259804.
- Matured sampled outcomes across 1/6/24/48h: 156344; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51822711188 · **Generation:** 5398 · **Legacy run:** 51822711188
**Main quote time:** 2026-12-25T17:41:26.473273+00:00 · **Legacy report time:** 2026-12-25T17:41:55.270328+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70375 | 75.29 | -0.40% | 0.96x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | XMR/USD | 393.95 | 70.51 | +0.26% | 0.65x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.03778 | 61.59 | -0.21% | 0.73x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 4 | CC/USD | 0.08569 | 61.41 | -0.09% | 0.65x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD | 1568.65 | 60.03 | -0.14% | 1.21x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | PEARL/USD ⭐ | 1.458 | 56.84 | +0.44% | 2.39x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD | 49348.7 | 54.15 | -0.24% | 0.80x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | CAP/USD | 0.104181 | 47.41 | -3.41% | 0.72x | WEAK 19/100 | EXTREME 92/100 | Do nothing |
| 9 | RIVER/USD | 1.2893 | 43.30 | -0.63% | 3.20x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 10 | BNB/USD | 464.72 | 33.82 | -0.14% | 0.82x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4577 | 47.05 | +0.44% | 2.39x | 11518 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
