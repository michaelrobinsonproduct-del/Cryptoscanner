# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T04:57:17.471439+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49466738015
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0e9e79b28631f76e0df82c9e7adf5893bdb02c53 (atomic ledger/results publication)
**Ledger generation:** 4207 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 115.03 | 76.392 | 63.435 | +3.45% | -0.41% | 2.91x | 8.7 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.3024 | 73.802 | 53.165 | +0.30% | +1.18% | 2.48x | 7.8 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00775 | 72.069 | 74.605 | +6.60% | +0.13% | 0.68x | 25.8 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09331 | 71.988 | 55.966 | +2.54% | +0.20% | 3.58x | 10.7 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.0348 | 69.466 | 53.927 | +1.13% | +0.17% | 2.47x | 2.9 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SAPIEN/USD | 0.04132 | 66.404 | 69.989 | +7.55% | +0.83% | 0.23x | 14.6 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ADA/USD | 0.1181 | 59.791 | 43.537 | +0.34% | +0.25% | 2.50x | 6.0 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XAUT/USD | 3681.2 | 54.795 | 39.455 | +0.94% | +0.07% | 7.83x | 0.3 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2329 | 53.979 | 48.511 | +3.24% | +0.96% | 1.07x | 12.9 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5461 | 52.239 | 39.438 | +0.91% | +0.68% | 1.94x | 1.8 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ZEC/USD | 635.49 | 50.741 | 54.318 | +0.44% | +0.76% | 0.26x | 7.6 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 144.8004 | 50.468 | 51.437 | +0.32% | +0.04% | 0.88x | 11.6 | 2026-12-15T04:57:10.212511+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 74.605 | 0.00775 | +0.13% | 0.68x |
| 2 | SAPIEN/USD | 69.989 | 0.04132 | +0.83% | 0.23x |
| 3 | QNT/USD | 63.435 | 115.03 | -0.41% | 2.91x |
| 4 | ALGO/USD | 55.966 | 0.09331 | +0.20% | 3.58x |
| 5 | ZEC/USD | 54.318 | 635.49 | +0.76% | 0.26x |
| 6 | NIGHT/USD | 53.927 | 0.0348 | +0.17% | 2.47x |
| 7 | NEAR/USD | 53.165 | 2.3024 | +1.18% | 2.48x |
| 8 | TAO/USD | 51.437 | 144.8004 | +0.04% | 0.88x |
| 9 | TIA/USD | 48.511 | 0.2329 | +0.96% | 1.07x |
| 10 | ADA/USD | 43.537 | 0.1181 | +0.25% | 2.50x |
| 11 | XAUT/USD | 39.455 | 3681.2 | +0.07% | 7.83x |
| 12 | DOT/USD | 39.438 | 0.5461 | +0.68% | 1.94x |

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

- Persisted scans: 4207; predictions: 40424; observations: 2544960.
- Matured sampled outcomes across 1/6/24/48h: 120669; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49466738015 · **Generation:** 4207 · **Legacy run:** 49466738015
**Main quote time:** 2026-12-15T04:57:17.471439+00:00 · **Legacy report time:** 2026-12-15T04:57:37.909466+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 115.03 | 76.39 | -0.41% | 2.91x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.3024 | 73.80 | +1.18% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00775 | 72.07 | +0.13% | 0.68x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09331 | 71.99 | +0.20% | 3.58x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.0348 | 69.47 | +0.17% | 2.47x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | SAPIEN/USD | 0.04132 | 66.40 | +0.83% | 0.23x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 7 | ADA/USD | 0.1181 | 59.79 | +0.25% | 2.50x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | XAUT/USD | 3681.2 | 54.80 | +0.07% | 7.83x | STRONG 72/100 | HIGH 60/100 | Watch |
| 9 | TIA/USD ⭐ | 0.2329 | 53.98 | +0.96% | 1.07x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 10 | DOT/USD ⭐ | 0.5461 | 52.24 | +0.68% | 1.94x | STRONG 81/100 | HIGH 60/100 | Consider small entry |
| 11 | ZEC/USD | 635.49 | 50.74 | +0.76% | 0.26x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 144.8004 | 50.47 | +0.04% | 0.88x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD | 0.4489 | 69.72 | +0.22% | 3.47x | 6650 | STRONG 85/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09331 | 69.21 | +0.20% | 3.58x | 6702 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TIA/USD ⭐ | 0.2325 | 66.87 | +0.96% | 1.07x | 2310 | STRONG 78/100 | HIGH 67/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.0348 | 61.70 | +0.17% | 2.47x | 19477 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD | 0.1013 | 59.31 | +0.30% | 2.71x | 3296 | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.3042 | 58.12 | +1.18% | 2.48x | 22413 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 7 | DOT/USD ⭐ | 0.5461 | 52.42 | +0.68% | 1.94x | 10228 | STRONG 81/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, ALGO/USD, NIGHT/USD, TIA/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
