# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T12:41:53.449824+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51948440154
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22d565b39adf972142b9835141a06e3d76a61928 (atomic ledger/results publication)
**Ledger generation:** 5474 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00914 | 74.012 | 58.464 | +6.28% | +0.11% | 3.30x | 32.8 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | TAO/USD | 176.2734 | 60.942 | 60.611 | +1.47% | +0.09% | 0.99x | 9.3 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.72133 | 47.168 | 51.879 | +2.28% | -0.68% | 0.87x | 15.2 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.09072 | 45.602 | 51.544 | +2.27% | -0.42% | 0.61x | 6.6 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.107704 | 41.573 | 47.322 | +2.79% | -0.71% | 0.78x | 22.8 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | VVV/USD | 32.645 | 39.821 | 34.952 | +0.62% | +0.00% | 1.49x | 8.0 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |
| 7 | 2Z/USD | 0.01367 | 14.165 | 25.192 | +2.32% | -1.99% | 0.89x | 43.8 | 2026-12-26T12:41:49.344969+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 60.611 | 176.2734 | +0.09% | 0.99x |
| 2 | FUN/USD | 58.464 | 0.00914 | +0.11% | 3.30x |
| 3 | DGAI/USD | 51.879 | 0.72133 | -0.68% | 0.87x |
| 4 | CC/USD | 51.544 | 0.09072 | -0.42% | 0.61x |
| 5 | CAP/USD | 47.322 | 0.107704 | -0.71% | 0.78x |
| 6 | VVV/USD | 34.952 | 32.645 | +0.00% | 1.49x |
| 7 | 2Z/USD | 25.192 | 0.01367 | -1.99% | 0.89x |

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

- Persisted scans: 5474; predictions: 53036; observations: 3305631.
- Matured sampled outcomes across 1/6/24/48h: 159659; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51948440154 · **Generation:** 5474 · **Legacy run:** 51948440154
**Main quote time:** 2026-12-26T12:41:53.449824+00:00 · **Legacy report time:** 2026-12-26T12:42:22.781262+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00914 | 74.01 | +0.11% | 3.30x | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 2 | TAO/USD | 176.2734 | 60.94 | +0.09% | 0.99x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD | 0.72133 | 47.17 | -0.68% | 0.87x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | CC/USD | 0.09072 | 45.60 | -0.42% | 0.61x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | CAP/USD | 0.107704 | 41.57 | -0.71% | 0.78x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | VVV/USD | 32.645 | 39.82 | +0.00% | 1.49x | MODERATE 55/100 | HIGH 60/100 | Watch |
| 7 | 2Z/USD | 0.01367 | 14.17 | -1.99% | 0.89x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00914 | 72.70 | +0.11% | 3.30x | 1898 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
