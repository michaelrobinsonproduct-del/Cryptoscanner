# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T00:59:19.085072+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49687843473
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b21ec880812591abf47b39d96f1ce625da0a3d92 (atomic ledger/results publication)
**Ledger generation:** 4317 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.32332 | 77.832 | 57.661 | +4.84% | +1.03% | 7.58x | 17.4 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | STRONG 89/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ZRX/USD | 0.06478 | 56.172 | 44.649 | +3.95% | +2.26% | 1.02x | 27.9 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | ETH/USD | 1385.89 | 55.123 | 58.380 | +0.49% | -0.17% | 0.76x | 0.1 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | AVAX/USD | 5.511 | 52.476 | 40.323 | +0.38% | -0.29% | 2.36x | 3.6 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XLM/USD | 0.11708 | 49.180 | 49.346 | +0.41% | -0.06% | 1.01x | 5.6 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ADA/USD | 0.119783 | 45.717 | 42.391 | +0.28% | -0.26% | 1.46x | 6.3 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 3.8054 | 44.252 | 38.211 | +0.27% | -0.30% | 1.76x | 5.3 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5361 | 43.011 | 37.181 | +0.47% | +0.30% | 1.43x | 3.7 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.471e-06 | 42.344 | 44.039 | +0.41% | -0.29% | 0.97x | 2.9 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0442535 | 38.765 | 44.093 | +0.39% | -0.27% | 0.60x | 7.1 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRUST/USD | 0.0745 | 32.366 | 33.165 | +0.30% | -1.48% | 1.66x | 5.4 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2315 | 29.574 | 39.488 | +1.45% | -0.82% | 0.42x | 4.3 | 2026-12-16T00:59:09.888940+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.380 | 1385.89 | -0.17% | 0.76x |
| 2 | DRV/USD | 57.661 | 0.32332 | +1.03% | 7.58x |
| 3 | XLM/USD | 49.346 | 0.11708 | -0.06% | 1.01x |
| 4 | ZRX/USD | 44.649 | 0.06478 | +2.26% | 1.02x |
| 5 | XDG/USD | 44.093 | 0.0442535 | -0.27% | 0.60x |
| 6 | PEPE/USD | 44.039 | 3.471e-06 | -0.29% | 0.97x |
| 7 | ADA/USD | 42.391 | 0.119783 | -0.26% | 1.46x |
| 8 | AVAX/USD | 40.323 | 5.511 | -0.29% | 2.36x |
| 9 | TIA/USD | 39.488 | 0.2315 | -0.82% | 0.42x |
| 10 | UNI/USD | 38.211 | 3.8054 | -0.30% | 1.76x |
| 11 | DOT/USD | 37.181 | 0.5361 | +0.30% | 1.43x |
| 12 | TRUST/USD | 33.165 | 0.0745 | -1.48% | 1.66x |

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

- Persisted scans: 4317; predictions: 41698; observations: 2610359.
- Matured sampled outcomes across 1/6/24/48h: 123101; gap abstentions: 38726. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49687843473 · **Generation:** 4317 · **Legacy run:** 49687843473
**Main quote time:** 2026-12-16T00:59:19.085072+00:00 · **Legacy report time:** 2026-12-16T00:59:55.085983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.32332 | 77.83 | +1.03% | 7.58x | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 2 | ZRX/USD ⭐ | 0.06478 | 56.17 | +2.26% | 1.02x | MODERATE 63/100 | EXTREME 86/100 | Do nothing |
| 3 | ETH/USD | 1385.89 | 55.12 | -0.17% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | AVAX/USD | 5.511 | 52.48 | -0.29% | 2.36x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | XLM/USD | 0.11708 | 49.18 | -0.06% | 1.01x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD | 0.119783 | 45.72 | -0.26% | 1.46x | WEAK 43/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD | 3.8054 | 44.25 | -0.30% | 1.76x | WEAK 42/100 | HIGH 61/100 | Watch |
| 8 | DOT/USD | 0.5361 | 43.01 | +0.30% | 1.43x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 9 | PEPE/USD | 3.471e-06 | 42.34 | -0.29% | 0.97x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 10 | XDG/USD | 0.0442535 | 38.76 | -0.27% | 0.60x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRUST/USD | 0.0745 | 32.37 | -1.48% | 1.66x | WEAK 36/100 | VERY_HIGH 70/100 | Do nothing |
| 12 | TIA/USD | 0.2315 | 29.57 | -0.82% | 0.42x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.32334 | 72.88 | +1.03% | 7.58x | 1474 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 2 | ZRX/USD ⭐ | 0.06441 | 62.09 | +2.26% | 1.02x | 1728 | MODERATE 66/100 | EXTREME 86/100 | Do nothing |
| 3 | ZBCN/USD | 0.001419 | 55.65 | +0.85% | 3.19x | 5724 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** DRV/USD, ZRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
