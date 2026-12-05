# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T13:00:37.373374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47522130905
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 524f0ed4b80d9a4702d7c88260a9c670984fc1c6 (atomic ledger/results publication)
**Ledger generation:** 3127 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.35566 | 70.568 | 63.720 | +4.47% | -1.63% | 2.53x | 14.6 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | CT/USD | 0.1317 | 65.287 | 59.249 | +6.12% | -1.79% | 5.23x | 30.4 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | SKY/USD | 0.04117 | 57.647 | 50.769 | +2.92% | -1.62% | 3.51x | 9.7 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 4 | BILL/USD | 0.003351 | 53.120 | 62.856 | +5.38% | -2.28% | 1.17x | 14.9 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | TON/USD | 0.696 | 29.453 | 41.792 | +1.31% | -1.98% | 0.75x | 14.4 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | VVV/USD | 21.729 | 27.911 | 47.721 | +0.51% | -4.28% | 1.16x | 21.7 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.81446 | 27.454 | 32.138 | +1.37% | -0.80% | 0.93x | 42.4 | 2026-12-05T13:00:34.839017+00:00 | Not calibrated | WEAK 4/100 | EXTREME 90/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 63.720 | 0.35566 | -1.63% | 2.53x |
| 2 | BILL/USD | 62.856 | 0.003351 | -2.28% | 1.17x |
| 3 | CT/USD | 59.249 | 0.1317 | -1.79% | 5.23x |
| 4 | SKY/USD | 50.769 | 0.04117 | -1.62% | 3.51x |
| 5 | VVV/USD | 47.721 | 21.729 | -4.28% | 1.16x |
| 6 | TON/USD | 41.792 | 0.696 | -1.98% | 0.75x |
| 7 | DGAI/USD | 32.138 | 0.81446 | -0.80% | 0.93x |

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

- Persisted scans: 3127; predictions: 28504; observations: 1896435.
- Matured sampled outcomes across 1/6/24/48h: 78812; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47522130905 · **Generation:** 3127 · **Legacy run:** 47522130905
**Main quote time:** 2026-12-05T13:00:37.373374+00:00 · **Legacy report time:** 2026-12-05T13:01:10.969587+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD | 0.35566 | 70.57 | -1.63% | 2.53x | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | CT/USD | 0.1317 | 65.29 | -1.79% | 5.23x | MODERATE 53/100 | EXTREME 89/100 | Do nothing |
| 3 | SKY/USD | 0.04117 | 57.65 | -1.62% | 3.51x | MODERATE 59/100 | VERY_HIGH 70/100 | Do nothing |
| 4 | BILL/USD | 0.003351 | 53.12 | -2.28% | 1.17x | WEAK 32/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | TON/USD | 0.696 | 29.45 | -1.98% | 0.75x | WEAK 15/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | VVV/USD | 21.729 | 27.91 | -4.28% | 1.16x | WEAK 14/100 | VERY_HIGH 84/100 | Do nothing |
| 7 | DGAI/USD | 0.81446 | 27.45 | -0.80% | 0.93x | WEAK 4/100 | EXTREME 90/100 | Do nothing |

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
