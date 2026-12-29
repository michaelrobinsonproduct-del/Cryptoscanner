# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T12:53:31.071256+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52524151169
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4f45d4408387a5da35ca4178f461f34a4217a888 (atomic ledger/results publication)
**Ledger generation:** 5804 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.701 | 110.200 | 87.673 | +5.41% | +1.51% | 6.17x | 10.3 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PENGU/USD | 0.003488 | 74.576 | 71.404 | +10.00% | -0.60% | 1.62x | 17.2 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LTC/USD | 39.99 | 72.364 | 56.738 | +0.43% | +0.13% | 3.79x | 2.5 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2393 | 64.321 | 63.716 | +1.50% | -0.27% | 1.20x | 3.6 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.09318 | 60.961 | 69.786 | +5.29% | -0.27% | 0.25x | 25.8 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 821.72 | 58.237 | 57.010 | +0.57% | +0.33% | 0.96x | 4.0 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | AKE/USD | 0.0003978 | 50.532 | 59.545 | +7.00% | -0.12% | 0.16x | 34.9 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 20/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.10819 | 47.502 | 50.995 | +1.48% | -0.48% | 0.89x | 7.4 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.28575 | 44.074 | 41.470 | +0.51% | -0.10% | 1.31x | 0.0 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.02958 | 42.808 | 44.985 | +2.21% | +0.00% | 0.78x | 3.4 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.772e-06 | 38.030 | 37.103 | +0.48% | +0.00% | 1.09x | 5.3 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 12 | UNI/USD | 4.6561 | 33.492 | 41.094 | +0.41% | +0.01% | 0.23x | 5.2 | 2026-12-29T12:53:22.232026+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.673 | 38.701 | +1.51% | 6.17x |
| 2 | PENGU/USD | 71.404 | 0.003488 | -0.60% | 1.62x |
| 3 | CC/USD | 69.786 | 0.09318 | -0.27% | 0.25x |
| 4 | NEAR/USD | 63.716 | 2.2393 | -0.27% | 1.20x |
| 5 | AKE/USD | 59.545 | 0.0003978 | -0.12% | 0.16x |
| 6 | ZEC/USD | 57.010 | 821.72 | +0.33% | 0.96x |
| 7 | LTC/USD | 56.738 | 39.99 | +0.13% | 3.79x |
| 8 | ALGO/USD | 50.995 | 0.10819 | -0.48% | 0.89x |
| 9 | ZAMA/USD | 44.985 | 0.02958 | +0.00% | 0.78x |
| 10 | TRX/USD | 41.470 | 0.28575 | -0.10% | 1.31x |
| 11 | UNI/USD | 41.094 | 4.6561 | +0.01% | 0.23x |
| 12 | PEPE/USD | 37.103 | 3.772e-06 | +0.00% | 1.09x |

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

- Persisted scans: 5804; predictions: 55732; observations: 3505038.
- Matured sampled outcomes across 1/6/24/48h: 169621; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52524151169 · **Generation:** 5804 · **Legacy run:** 52524151169
**Main quote time:** 2026-12-29T12:53:31.071256+00:00 · **Legacy report time:** 2026-12-29T12:54:03.335962+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.701 | 110.20 | +1.51% | 6.17x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PENGU/USD | 0.003488 | 74.58 | -0.60% | 1.62x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 3 | LTC/USD ⭐ | 39.99 | 72.36 | +0.13% | 3.79x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.2393 | 64.32 | -0.27% | 1.20x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | CC/USD | 0.09318 | 60.96 | -0.27% | 0.25x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 6 | ZEC/USD | 821.72 | 58.24 | +0.33% | 0.96x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | AKE/USD | 0.0003978 | 50.53 | -0.12% | 0.16x | WEAK 20/100 | EXTREME 93/100 | Do nothing |
| 8 | ALGO/USD | 0.10819 | 47.50 | -0.48% | 0.89x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 9 | TRX/USD | 0.28575 | 44.07 | -0.10% | 1.31x | WEAK 42/100 | HIGH 61/100 | Watch |
| 10 | ZAMA/USD | 0.02958 | 42.81 | +0.00% | 0.78x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 11 | PEPE/USD | 3.772e-06 | 38.03 | +0.00% | 1.09x | WEAK 44/100 | HIGH 67/100 | Watch |
| 12 | UNI/USD | 4.6561 | 33.49 | +0.01% | 0.23x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.701 | 97.52 | +1.51% | 6.17x | 17973 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 39.99 | 60.50 | +0.13% | 3.79x | 14551 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
