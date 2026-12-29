# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T12:14:31.441729+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52516658887
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 79bcb1bb3c20110652e0ebf5f6930a4b4afccb7f (atomic ledger/results publication)
**Ledger generation:** 5800 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09599 | 96.808 | 89.475 | +8.46% | +0.49% | 1.49x | 4.2 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003414 | 91.548 | 72.706 | +7.66% | +0.77% | 3.11x | 11.7 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.2347 | 77.376 | 61.803 | +1.29% | +0.28% | 2.42x | 4.5 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10873 | 72.316 | 54.916 | +1.99% | +0.48% | 2.91x | 7.4 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 38.163 | 63.660 | 77.475 | +3.94% | -0.98% | 0.11x | 10.2 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | PROS/USD | 0.5828 | 51.878 | 52.258 | +3.44% | -0.09% | 1.00x | 5.2 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00039133 | 44.537 | 53.976 | +5.26% | -1.67% | 0.89x | 29.7 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | WEAK 17/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.286376 | 36.958 | 42.367 | +0.73% | -0.06% | 0.49x | 1.5 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.02958 | 36.138 | 44.983 | +2.21% | -0.20% | 0.22x | 3.4 | 2026-12-29T12:14:23.532402+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.475 | 0.09599 | +0.49% | 1.49x |
| 2 | VVV/USD | 77.475 | 38.163 | -0.98% | 0.11x |
| 3 | PENGU/USD | 72.706 | 0.003414 | +0.77% | 3.11x |
| 4 | NEAR/USD | 61.803 | 2.2347 | +0.28% | 2.42x |
| 5 | ALGO/USD | 54.916 | 0.10873 | +0.48% | 2.91x |
| 6 | AKE/USD | 53.976 | 0.00039133 | -1.67% | 0.89x |
| 7 | PROS/USD | 52.258 | 0.5828 | -0.09% | 1.00x |
| 8 | ZAMA/USD | 44.983 | 0.02958 | -0.20% | 0.22x |
| 9 | TRX/USD | 42.367 | 0.286376 | -0.06% | 0.49x |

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

- Persisted scans: 5800; predictions: 55686; observations: 3502619.
- Matured sampled outcomes across 1/6/24/48h: 169497; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52516658887 · **Generation:** 5800 · **Legacy run:** 52516658887
**Main quote time:** 2026-12-29T12:14:31.441729+00:00 · **Legacy report time:** 2026-12-29T12:15:12.513563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09599 | 96.81 | +0.49% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003414 | 91.55 | +0.77% | 3.11x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.2347 | 77.38 | +0.28% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.10873 | 72.32 | +0.48% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD | 38.163 | 63.66 | -0.98% | 0.11x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | PROS/USD | 0.5828 | 51.88 | -0.09% | 1.00x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 7 | AKE/USD | 0.00039133 | 44.54 | -1.67% | 0.89x | WEAK 17/100 | EXTREME 89/100 | Do nothing |
| 8 | TRX/USD | 0.286376 | 36.96 | -0.06% | 0.49x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ZAMA/USD | 0.02958 | 36.14 | -0.20% | 0.22x | WEAK 23/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09592 | 86.31 | +0.19% | 1.31x | 12905 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003407 | 84.46 | +0.50% | 2.89x | 2663 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.2335 | 66.27 | +0.13% | 3.15x | 12118 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10874 | 62.55 | +0.45% | 1.16x | 7388 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, PENGU/USD, NEAR/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
