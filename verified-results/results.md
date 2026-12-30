# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T19:05:55.350631+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52818565202
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 02516a5383fb90d8cf5c4bc373f4f5498010fd8d (atomic ledger/results publication)
**Ledger generation:** 5973 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09634 | 113.341 | 99.481 | +7.55% | +0.20% | 2.29x | 1.0 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 940 | 111.272 | 97.394 | +8.69% | -0.22% | 2.50x | 5.2 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4462 | 101.165 | 96.933 | +7.31% | +0.50% | 1.17x | 6.1 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.042 | 89.579 | 73.030 | +2.92% | +0.31% | 4.37x | 4.8 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | DASH/USD | 32.581 | 85.733 | 93.400 | +11.57% | -0.93% | 0.70x | 12.0 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11825 | 71.722 | 79.168 | +4.06% | -0.12% | 0.31x | 8.5 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003427 | 71.564 | 75.052 | +4.58% | -1.55% | 1.43x | 5.8 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.7083 | 70.886 | 82.092 | +4.33% | -0.43% | 0.09x | 6.4 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1557.13 | 57.517 | 64.510 | +1.36% | -0.16% | 0.38x | 0.1 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XBT/USD | 48250.1 | 53.562 | 58.300 | +0.47% | -0.20% | 0.63x | 0.0 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | JTO/USD | 0.17355 | 49.070 | 38.892 | +1.25% | -0.96% | 8.88x | 1.7 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.426 | 44.651 | 45.779 | +1.81% | -0.12% | 0.95x | 5.6 | 2026-12-30T19:05:47.450077+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.481 | 0.09634 | +0.20% | 2.29x |
| 2 | ZEC/USD | 97.394 | 940 | -0.22% | 2.50x |
| 3 | NEAR/USD | 96.933 | 2.4462 | +0.50% | 1.17x |
| 4 | DASH/USD | 93.400 | 32.581 | -0.93% | 0.70x |
| 5 | UNI/USD | 82.092 | 4.7083 | -0.43% | 0.09x |
| 6 | ALGO/USD | 79.168 | 0.11825 | -0.12% | 0.31x |
| 7 | PENGU/USD | 75.052 | 0.003427 | -1.55% | 1.43x |
| 8 | NIGHT/USD | 73.030 | 0.042 | +0.31% | 4.37x |
| 9 | ETH/USD | 64.510 | 1557.13 | -0.16% | 0.38x |
| 10 | XBT/USD | 58.300 | 48250.1 | -0.20% | 0.63x |
| 11 | PEARL/USD | 45.779 | 1.426 | -0.12% | 0.95x |
| 12 | JTO/USD | 38.892 | 0.17355 | -0.96% | 8.88x |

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

- Persisted scans: 5973; predictions: 57706; observations: 3607186.
- Matured sampled outcomes across 1/6/24/48h: 176234; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52818565202 · **Generation:** 5973 · **Legacy run:** 52818565202
**Main quote time:** 2026-12-30T19:05:55.350631+00:00 · **Legacy report time:** 2026-12-30T19:06:32.165215+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09634 | 113.34 | +0.20% | 2.29x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 940 | 111.27 | -0.22% | 2.50x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.4462 | 101.17 | +0.50% | 1.17x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.042 | 89.58 | +0.31% | 4.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DASH/USD | 32.581 | 85.73 | -0.93% | 0.70x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 6 | ALGO/USD | 0.11825 | 71.72 | -0.12% | 0.31x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | PENGU/USD | 0.003427 | 71.56 | -1.55% | 1.43x | MODERATE 56/100 | HIGH 65/100 | Do nothing |
| 8 | UNI/USD | 4.7083 | 70.89 | -0.43% | 0.09x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1557.13 | 57.52 | -0.16% | 0.38x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XBT/USD | 48250.1 | 53.56 | -0.20% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | JTO/USD | 0.17355 | 49.07 | -0.96% | 8.88x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 12 | PEARL/USD | 1.426 | 44.65 | -0.12% | 0.95x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09634 | 100.00 | +0.20% | 2.29x | 17198 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4506 | 87.51 | +0.50% | 1.17x | 26734 | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.042 | 86.40 | +0.31% | 4.37x | 31467 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, NEAR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
