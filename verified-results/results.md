# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T16:35:47.082737+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51625061691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f2f096121db188c401b7a12d6242b9357c7316e1 (atomic ledger/results publication)
**Ledger generation:** 5291 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49752.2 | 88.409 | 95.908 | +5.85% | -0.15% | 0.33x | 0.0 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 773.86 | 86.336 | 96.315 | +8.73% | -0.43% | 0.22x | 7.4 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.00304 | 81.326 | 87.078 | +8.88% | -0.13% | 0.49x | 9.8 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | VVV/USD | 33.87 | 79.944 | 78.933 | +4.54% | +0.22% | 0.99x | 15.7 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81302 | 77.410 | 89.233 | +5.00% | -0.55% | 0.09x | 1.6 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ADA/USD | 0.133364 | 76.669 | 74.474 | +4.65% | -0.11% | 1.28x | 6.8 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1323 | 76.464 | 82.430 | +5.00% | +0.38% | 0.21x | 15.1 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 61.55 | 75.349 | 82.466 | +4.04% | -0.40% | 0.49x | 1.6 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | CC/USD | 0.08213 | 74.547 | 62.090 | +3.96% | -0.51% | 2.73x | 1.2 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ETH/USD | 1580.72 | 74.204 | 80.759 | +3.68% | -0.26% | 0.47x | 0.1 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.461 | 71.845 | 76.415 | +6.68% | +0.04% | 0.52x | 8.1 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | LTC/USD | 42.4 | 71.682 | 55.973 | +0.31% | +0.14% | 6.68x | 2.4 | 2026-12-24T16:35:41.047292+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.315 | 773.86 | -0.43% | 0.22x |
| 2 | XBT/USD | 95.908 | 49752.2 | -0.15% | 0.33x |
| 3 | XRP/USD | 89.233 | 0.81302 | -0.55% | 0.09x |
| 4 | PUMP/USD | 87.078 | 0.00304 | -0.13% | 0.49x |
| 5 | SOL/USD | 82.466 | 61.55 | -0.40% | 0.49x |
| 6 | ENA/USD | 82.430 | 0.1323 | +0.38% | 0.21x |
| 7 | ETH/USD | 80.759 | 1580.72 | -0.26% | 0.47x |
| 8 | VVV/USD | 78.933 | 33.87 | +0.22% | 0.99x |
| 9 | LIGHTER/USD | 76.415 | 2.461 | +0.04% | 0.52x |
| 10 | ADA/USD | 74.474 | 0.133364 | -0.11% | 1.28x |
| 11 | CC/USD | 62.090 | 0.08213 | -0.51% | 2.73x |
| 12 | LTC/USD | 55.973 | 42.4 | +0.14% | 6.68x |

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

- Persisted scans: 5291; predictions: 51234; observations: 3195286.
- Matured sampled outcomes across 1/6/24/48h: 151651; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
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

**Writer:** 51625061691 · **Generation:** 5291 · **Legacy run:** 51625061691
**Main quote time:** 2026-12-24T16:35:47.082737+00:00 · **Legacy report time:** 2026-12-24T16:36:07.313608+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49752.2 | 88.41 | -0.15% | 0.33x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 773.86 | 86.34 | -0.43% | 0.22x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 3 | PUMP/USD | 0.00304 | 81.33 | -0.13% | 0.49x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 4 | VVV/USD | 33.87 | 79.94 | +0.22% | 0.99x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.81302 | 77.41 | -0.55% | 0.09x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | ADA/USD | 0.133364 | 76.67 | -0.11% | 1.28x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD | 0.1323 | 76.46 | +0.38% | 0.21x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 61.55 | 75.35 | -0.40% | 0.49x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 9 | CC/USD | 0.08213 | 74.55 | -0.51% | 2.73x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 10 | ETH/USD | 1580.72 | 74.20 | -0.26% | 0.47x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | LIGHTER/USD | 2.461 | 71.85 | +0.04% | 0.52x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 12 | LTC/USD | 42.4 | 71.68 | +0.14% | 6.68x | STRONG 81/100 | HIGH 55/100 | Watch |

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
