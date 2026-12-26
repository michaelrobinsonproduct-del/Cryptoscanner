# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T19:11:21.558371+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51994259546
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d755e6b67bdc4edb00223c80057500373d2c2f7 (atomic ledger/results publication)
**Ledger generation:** 5501 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5443 | 81.847 | 73.553 | +9.61% | -1.34% | 4.27x | 7.4 | 2026-12-26T19:11:17.347265+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 2 | TAO/USD | 181.6271 | 79.490 | 82.894 | +4.55% | +0.39% | 0.46x | 7.9 | 2026-12-26T19:11:17.347265+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00897 | 53.766 | 50.111 | +4.30% | -0.33% | 1.53x | 22.3 | 2026-12-26T19:11:17.347265+00:00 | Not calibrated | WEAK 37/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.08909 | 39.142 | 34.839 | +0.43% | -0.69% | 1.78x | 10.1 | 2026-12-26T19:11:17.347265+00:00 | Not calibrated | WEAK 35/100 | HIGH 67/100 | Watch | WATCH |
| 5 | VVV/USD | 33.085 | 38.736 | 48.526 | +1.98% | -0.57% | 0.31x | 5.4 | 2026-12-26T19:11:17.347265+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TON/USD | 0.738 | 25.930 | 21.497 | +0.55% | -0.14% | 1.51x | 27.2 | 2026-12-26T19:11:17.347265+00:00 | Not calibrated | WEAK 23/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 82.894 | 181.6271 | +0.39% | 0.46x |
| 2 | ANTS/USD | 73.553 | 0.5443 | -1.34% | 4.27x |
| 3 | FUN/USD | 50.111 | 0.00897 | -0.33% | 1.53x |
| 4 | VVV/USD | 48.526 | 33.085 | -0.57% | 0.31x |
| 5 | CC/USD | 34.839 | 0.08909 | -0.69% | 1.78x |
| 6 | TON/USD | 21.497 | 0.738 | -0.14% | 1.51x |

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

- Persisted scans: 5501; predictions: 53226; observations: 3321911.
- Matured sampled outcomes across 1/6/24/48h: 160626; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51994259546 · **Generation:** 5501 · **Legacy run:** 51994259546
**Main quote time:** 2026-12-26T19:11:21.558371+00:00 · **Legacy report time:** 2026-12-26T19:11:47.060561+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.5443 | 81.85 | -1.34% | 4.27x | STRONG 71/100 | VERY_HIGH 70/100 | Do nothing |
| 2 | TAO/USD | 181.6271 | 79.49 | +0.39% | 0.46x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | FUN/USD | 0.00897 | 53.77 | -0.33% | 1.53x | WEAK 37/100 | EXTREME 85/100 | Do nothing |
| 4 | CC/USD | 0.08909 | 39.14 | -0.69% | 1.78x | WEAK 35/100 | HIGH 67/100 | Watch |
| 5 | VVV/USD | 33.085 | 38.74 | -0.57% | 0.31x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TON/USD | 0.738 | 25.93 | -0.14% | 1.51x | WEAK 23/100 | EXTREME 85/100 | Do nothing |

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
