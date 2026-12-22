# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T07:32:45.113483+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51000643918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4141f4e115032fc5c8e9ade24f7b448fe8d4b3a7 (atomic ledger/results publication)
**Ledger generation:** 4987 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3408 | 65.516 | 52.411 | +5.90% | -0.38% | 2.79x | 41.1 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 95/100 | Do nothing | WATCH |
| 2 | ONDO/USD | 0.15166 | 59.551 | 69.249 | +2.69% | -1.28% | 0.67x | 9.2 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | VVV/USD | 29.273 | 57.486 | 57.288 | +0.57% | -0.36% | 1.20x | 1.7 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73103 | 53.633 | 53.843 | +3.77% | -0.22% | 1.09x | 32.3 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | FET/USD | 0.0819 | 46.066 | 48.750 | +3.67% | -0.12% | 0.79x | 24.5 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 18/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4467 | 42.531 | 41.449 | +1.94% | -0.07% | 1.14x | 15.2 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.082 | 40.415 | 47.322 | +2.17% | +0.24% | 0.19x | 8.5 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | CAP/USD | 0.097028 | 34.968 | 39.865 | +1.59% | -0.61% | 0.81x | 6.1 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | WLD/USD | 0.2418 | 29.409 | 37.593 | +1.13% | -0.45% | 0.41x | 12.4 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | DCR/USD | 7.413 | 29.279 | 33.834 | +1.55% | -0.17% | 0.63x | 17.5 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | PROS/USD | 0.6768 | 23.135 | 30.981 | +1.64% | -2.11% | 1.27x | 23.6 | 2026-12-22T07:32:39.635563+00:00 | Not calibrated | WEAK 12/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 69.249 | 0.15166 | -1.28% | 0.67x |
| 2 | VVV/USD | 57.288 | 29.273 | -0.36% | 1.20x |
| 3 | DGAI/USD | 53.843 | 0.73103 | -0.22% | 1.09x |
| 4 | ENSO/USD | 52.411 | 0.3408 | -0.38% | 2.79x |
| 5 | FET/USD | 48.750 | 0.0819 | -0.12% | 0.79x |
| 6 | CC/USD | 47.322 | 0.082 | +0.24% | 0.19x |
| 7 | PEARL/USD | 41.449 | 1.4467 | -0.07% | 1.14x |
| 8 | CAP/USD | 39.865 | 0.097028 | -0.61% | 0.81x |
| 9 | WLD/USD | 37.593 | 0.2418 | -0.45% | 0.41x |
| 10 | DCR/USD | 33.834 | 7.413 | -0.17% | 0.63x |
| 11 | PROS/USD | 30.981 | 0.6768 | -2.11% | 1.27x |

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

- Persisted scans: 4987; predictions: 48532; observations: 3013261.
- Matured sampled outcomes across 1/6/24/48h: 142305; gap abstentions: 48682. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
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

**Writer:** 51000643918 · **Generation:** 4987 · **Legacy run:** 51000643918
**Main quote time:** 2026-12-22T07:32:45.113483+00:00 · **Legacy report time:** 2026-12-22T07:33:26.827287+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD | 0.3408 | 65.52 | -0.38% | 2.79x | MODERATE 48/100 | EXTREME 95/100 | Do nothing |
| 2 | ONDO/USD | 0.15166 | 59.55 | -1.28% | 0.67x | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | VVV/USD | 29.273 | 57.49 | -0.36% | 1.20x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | DGAI/USD | 0.73103 | 53.63 | -0.22% | 1.09x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | FET/USD | 0.0819 | 46.07 | -0.12% | 0.79x | WEAK 18/100 | EXTREME 85/100 | Do nothing |
| 6 | PEARL/USD | 1.4467 | 42.53 | -0.07% | 1.14x | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | CC/USD | 0.082 | 40.41 | +0.24% | 0.19x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 8 | CAP/USD | 0.097028 | 34.97 | -0.61% | 0.81x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | WLD/USD | 0.2418 | 29.41 | -0.45% | 0.41x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 10 | DCR/USD | 7.413 | 29.28 | -0.17% | 0.63x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 11 | PROS/USD | 0.6768 | 23.14 | -2.11% | 1.27x | WEAK 12/100 | EXTREME 89/100 | Do nothing |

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
