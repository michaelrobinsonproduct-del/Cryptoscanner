# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T22:06:28.579920+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49915380115
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3daa52ecaf68c71e7e852ca1c29d523a14de633e (atomic ledger/results publication)
**Ledger generation:** 4427 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.52 | 90.523 | 89.623 | +6.53% | +0.22% | 0.98x | 8.6 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 2 | AVAX/USD | 5.634 | 73.716 | 57.027 | +2.62% | +0.34% | 4.88x | 3.5 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FARTCOIN/USD | 0.0627 | 73.262 | 76.363 | +7.81% | -0.55% | 0.97x | 12.8 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 148.5266 | 68.059 | 69.924 | +2.85% | +0.41% | 0.61x | 10.1 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ZEC/USD | 631.07 | 65.463 | 68.266 | +2.28% | +0.94% | 0.25x | 5.4 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.579e-06 | 58.563 | 66.364 | +3.53% | -0.31% | 0.37x | 5.6 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ENA/USD | 0.0997 | 57.852 | 63.834 | +3.42% | +0.30% | 0.25x | 10.0 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TRX/USD | 0.280551 | 48.115 | 45.017 | +0.65% | +0.12% | 1.25x | 1.9 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003128 | 45.428 | 49.549 | +3.10% | +0.13% | 0.52x | 9.6 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ZEREBRO/USD | 0.02183 | 12.608 | 16.619 | +0.92% | +0.09% | 0.55x | 41.3 | 2026-12-16T22:06:21.234227+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.623 | 24.52 | +0.22% | 0.98x |
| 2 | FARTCOIN/USD | 76.363 | 0.0627 | -0.55% | 0.97x |
| 3 | TAO/USD | 69.924 | 148.5266 | +0.41% | 0.61x |
| 4 | ZEC/USD | 68.266 | 631.07 | +0.94% | 0.25x |
| 5 | PEPE/USD | 66.364 | 3.579e-06 | -0.31% | 0.37x |
| 6 | ENA/USD | 63.834 | 0.0997 | +0.30% | 0.25x |
| 7 | AVAX/USD | 57.027 | 5.634 | +0.34% | 4.88x |
| 8 | PENGU/USD | 49.549 | 0.003128 | +0.13% | 0.52x |
| 9 | TRX/USD | 45.017 | 0.280551 | +0.12% | 1.25x |
| 10 | ZEREBRO/USD | 16.619 | 0.02183 | +0.09% | 0.55x |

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

- Persisted scans: 4427; predictions: 43007; observations: 2676280.
- Matured sampled outcomes across 1/6/24/48h: 126607; gap abstentions: 40399. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49915380115 · **Generation:** 4427 · **Legacy run:** 49915380115
**Main quote time:** 2026-12-16T22:06:28.579920+00:00 · **Legacy report time:** 2026-12-16T22:07:03.264900+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.52 | 90.52 | +0.22% | 0.98x | STRONG 75/100 | HIGH 62/100 | Watch |
| 2 | AVAX/USD ⭐ | 5.634 | 73.72 | +0.34% | 4.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD | 0.0627 | 73.26 | -0.55% | 0.97x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD | 148.5266 | 68.06 | +0.41% | 0.61x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 5 | ZEC/USD | 631.07 | 65.46 | +0.94% | 0.25x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 3.579e-06 | 58.56 | -0.31% | 0.37x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ENA/USD | 0.0997 | 57.85 | +0.30% | 0.25x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 8 | TRX/USD | 0.280551 | 48.12 | +0.12% | 1.25x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | PENGU/USD | 0.003128 | 45.43 | +0.13% | 0.52x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 10 | ZEREBRO/USD | 0.02183 | 12.61 | +0.09% | 0.55x | WEAK 11/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AVAX/USD ⭐ | 5.636 | 77.10 | +0.34% | 4.88x | 4081 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD | 0.025943 | 73.02 | +0.13% | 1.78x | 2504 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
