# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T00:14:30.081003+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46327206912
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e4d101233ce7c5b374bb1ddcbf39d30c48c22eb8 (atomic ledger/results publication)
**Ledger generation:** 2372 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 758.04 | 72.422 | 59.204 | +1.02% | +0.72% | 1.96x | 5.8 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 186.0482 | 71.170 | 54.610 | +0.43% | +0.31% | 4.31x | 6.8 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 66.36 | 65.259 | 58.593 | +0.73% | +0.98% | 1.18x | 3.0 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.495e-06 | 64.688 | 48.103 | +0.69% | +0.32% | 6.06x | 5.7 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 25.783 | 58.873 | 49.494 | +0.57% | +0.21% | 1.83x | 10.1 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002688 | 55.259 | 39.510 | +0.98% | +0.15% | 3.84x | 7.4 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.9678 | 54.490 | 58.078 | +0.46% | -0.08% | 0.68x | 0.3 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6579 | 54.186 | 55.935 | +0.35% | +0.11% | 0.77x | 3.0 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 71.52 | 53.919 | 56.264 | +0.28% | +0.10% | 0.72x | 1.4 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 409.55 | 50.097 | 50.535 | +0.44% | +0.46% | 0.73x | 15.1 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XLM/USD | 0.122389 | 47.726 | 48.536 | +0.31% | +0.02% | 0.91x | 0.1 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.004385 | 47.033 | 35.404 | +0.32% | +0.18% | 2.07x | 2.3 | 2026-11-30T00:14:21.440213+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 59.204 | 758.04 | +0.72% | 1.96x |
| 2 | HYPE/USD | 58.593 | 66.36 | +0.98% | 1.18x |
| 3 | NEAR/USD | 58.078 | 2.9678 | -0.08% | 0.68x |
| 4 | SOL/USD | 56.264 | 71.52 | +0.10% | 0.72x |
| 5 | SUI/USD | 55.935 | 0.6579 | +0.11% | 0.77x |
| 6 | TAO/USD | 54.610 | 186.0482 | +0.31% | 4.31x |
| 7 | XMR/USD | 50.535 | 409.55 | +0.46% | 0.73x |
| 8 | VVV/USD | 49.494 | 25.783 | +0.21% | 1.83x |
| 9 | XLM/USD | 48.536 | 0.122389 | +0.02% | 0.91x |
| 10 | PEPE/USD | 48.103 | 3.495e-06 | +0.32% | 6.06x |
| 11 | PUMP/USD | 39.510 | 0.002688 | +0.15% | 3.84x |
| 12 | PENGU/USD | 35.404 | 0.004385 | +0.18% | 2.07x |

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

- Persisted scans: 2372; predictions: 20837; observations: 1436962.
- Matured sampled outcomes across 1/6/24/48h: 53313; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46327206912 · **Generation:** 2372 · **Legacy run:** 46327206912
**Main quote time:** 2026-11-30T00:14:30.081003+00:00 · **Legacy report time:** 2026-11-30T00:15:23.968596+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 758.04 | 72.42 | +0.72% | 1.96x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 186.0482 | 71.17 | +0.31% | 4.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 66.36 | 65.26 | +0.98% | 1.18x | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.495e-06 | 64.69 | +0.32% | 6.06x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD | 25.783 | 58.87 | +0.21% | 1.83x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | PUMP/USD | 0.002688 | 55.26 | +0.15% | 3.84x | STRONG 73/100 | HIGH 60/100 | Watch |
| 7 | NEAR/USD | 2.9678 | 54.49 | -0.08% | 0.68x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.6579 | 54.19 | +0.11% | 0.77x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 71.52 | 53.92 | +0.10% | 0.72x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 409.55 | 50.10 | +0.46% | 0.73x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | XLM/USD | 0.122389 | 47.73 | +0.02% | 0.91x | WEAK 44/100 | HIGH 62/100 | Watch |
| 12 | PENGU/USD | 0.004385 | 47.03 | +0.18% | 2.07x | MODERATE 69/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.11 | 55.46 | +0.58% | 1.90x | 20436 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 755.89 | 53.36 | +0.62% | 1.60x | 23022 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD | 0.1214 | 52.91 | +2.26% | 2.26x | 3226 | STRONG 81/100 | HIGH 60/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.49e-06 | 51.32 | +0.52% | 5.51x | 7962 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 185.7477 | 45.90 | +0.29% | 1.88x | 7738 | STRONG 78/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, TAO/USD, HYPE/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
