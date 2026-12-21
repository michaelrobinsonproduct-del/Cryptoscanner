# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T14:22:39.712329+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50819688843
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d1a9e4c0feb096b2d3885a23c1bbc9c12ffd4d96 (atomic ledger/results publication)
**Ledger generation:** 4890 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07665 | 42.014 | 35.363 | +0.71% | -0.25% | 1.79x | 3.9 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3198 | 35.077 | 42.458 | +2.53% | -0.80% | 0.66x | 12.5 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.64848 | 30.969 | 39.077 | +0.32% | -0.02% | 0.20x | 0.9 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 3.7933 | 28.304 | 32.257 | +0.68% | -0.55% | 0.88x | 11.6 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | DRIFT/USD | 0.005926 | 20.039 | 26.488 | +0.42% | +0.08% | 0.31x | 15.1 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04476 | 19.021 | 33.491 | +0.40% | -1.18% | 0.14x | 2.2 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 15/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | BILL/USD | 0.003496 | 1.872 | 15.759 | +0.72% | -2.80% | 1.01x | 40.0 | 2026-12-21T14:22:35.894695+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 42.458 | 0.3198 | -0.80% | 0.66x |
| 2 | AUD/USD | 39.077 | 0.64848 | -0.02% | 0.20x |
| 3 | CC/USD | 35.363 | 0.07665 | -0.25% | 1.79x |
| 4 | SKY/USD | 33.491 | 0.04476 | -1.18% | 0.14x |
| 5 | PIEVERSE/USD | 32.257 | 3.7933 | -0.55% | 0.88x |
| 6 | DRIFT/USD | 26.488 | 0.005926 | +0.08% | 0.31x |
| 7 | BILL/USD | 15.759 | 0.003496 | -2.80% | 1.01x |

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

- Persisted scans: 4890; predictions: 47859; observations: 2954680.
- Matured sampled outcomes across 1/6/24/48h: 141053; gap abstentions: 47571. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50819688843 · **Generation:** 4890 · **Legacy run:** 50819688843
**Main quote time:** 2026-12-21T14:22:39.712329+00:00 · **Legacy report time:** 2026-12-21T14:23:17.743214+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.07665 | 42.01 | -0.25% | 1.79x | WEAK 41/100 | HIGH 66/100 | Watch |
| 2 | ENSO/USD | 0.3198 | 35.08 | -0.80% | 0.66x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 3 | AUD/USD | 0.64848 | 30.97 | -0.02% | 0.20x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | PIEVERSE/USD | 3.7933 | 28.30 | -0.55% | 0.88x | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | DRIFT/USD | 0.005926 | 20.04 | +0.08% | 0.31x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 6 | SKY/USD | 0.04476 | 19.02 | -1.18% | 0.14x | WEAK 15/100 | EXTREME 85/100 | Do nothing |
| 7 | BILL/USD | 0.003496 | 1.87 | -2.80% | 1.01x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD | 7.461 | 28.92 | +0.48% | 1.00x | 3040 | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
