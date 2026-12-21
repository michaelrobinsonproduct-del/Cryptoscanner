# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T11:48:39.077347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50792470007
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1ca4e778951bc147571a23bd449c0be8ac769e6c (atomic ledger/results publication)
**Ledger generation:** 4879 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006183 | 55.286 | 56.419 | +4.78% | -1.23% | 1.50x | 16.2 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 2 | AUD/USD | 0.64803 | 54.350 | 39.604 | +0.26% | -0.05% | 3.18x | 0.9 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.3353 | 51.716 | 63.873 | +7.50% | -1.10% | 0.33x | 23.9 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | INJ/USD | 4.928 | 28.152 | 35.911 | +0.57% | +0.18% | 0.13x | 8.2 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 5 | PROS/USD | 0.6792 | 26.219 | 34.266 | +1.77% | -0.86% | 0.63x | 20.7 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | WEAK 8/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 3.8208 | 24.809 | 35.889 | +1.41% | -0.73% | 0.26x | 14.7 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00040132 | 23.908 | 28.552 | +1.35% | +0.42% | 0.33x | 25.2 | 2026-12-21T11:48:33.977297+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 63.873 | 0.3353 | -1.10% | 0.33x |
| 2 | DRIFT/USD | 56.419 | 0.006183 | -1.23% | 1.50x |
| 3 | AUD/USD | 39.604 | 0.64803 | -0.05% | 3.18x |
| 4 | INJ/USD | 35.911 | 4.928 | +0.18% | 0.13x |
| 5 | PIEVERSE/USD | 35.889 | 3.8208 | -0.73% | 0.26x |
| 6 | PROS/USD | 34.266 | 0.6792 | -0.86% | 0.63x |
| 7 | AKE/USD | 28.552 | 0.00040132 | +0.42% | 0.33x |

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

- Persisted scans: 4879; predictions: 47798; observations: 2948036.
- Matured sampled outcomes across 1/6/24/48h: 140910; gap abstentions: 47310. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50792470007 · **Generation:** 4879 · **Legacy run:** 50792470007
**Main quote time:** 2026-12-21T11:48:39.077347+00:00 · **Legacy report time:** 2026-12-21T11:49:12.026467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006183 | 55.29 | -1.23% | 1.50x | WEAK 43/100 | VERY_HIGH 83/100 | Do nothing |
| 2 | AUD/USD | 0.64803 | 54.35 | -0.05% | 3.18x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | ENSO/USD | 0.3353 | 51.72 | -1.10% | 0.33x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 4 | INJ/USD | 4.928 | 28.15 | +0.18% | 0.13x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 5 | PROS/USD | 0.6792 | 26.22 | -0.86% | 0.63x | WEAK 8/100 | EXTREME 93/100 | Do nothing |
| 6 | PIEVERSE/USD | 3.8208 | 24.81 | -0.73% | 0.26x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 7 | AKE/USD | 0.00040132 | 23.91 | +0.42% | 0.33x | WEAK 32/100 | EXTREME 87/100 | Do nothing |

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
