# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T06:39:36.620256+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47282387931
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 94e8d7da9c91b0be34e08fc40900d2ec9a40329b (atomic ledger/results publication)
**Ledger generation:** 2963 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09956 | 97.236 | 87.601 | +5.95% | +0.94% | 1.49x | 18.1 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CT/USD | 0.1482 | 64.958 | 53.380 | +4.51% | +1.30% | 1.51x | 20.2 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ADA/USD | 0.141157 | 59.372 | 53.209 | +0.38% | +0.54% | 1.35x | 8.9 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5939 | 53.952 | 53.013 | +2.43% | +0.78% | 0.71x | 19.5 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1392 | 53.522 | 46.843 | +3.11% | +0.88% | 1.23x | 14.4 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.324e-06 | 50.343 | 52.389 | +0.27% | +0.83% | 0.38x | 9.0 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FLR/USD | 0.004448 | 50.067 | 35.289 | +0.52% | +0.16% | 2.40x | 4.5 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SPX/USD | 0.2694 | 49.004 | 36.491 | +1.28% | +0.53% | 1.99x | 14.9 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 9 | GALA/USD | 0.001335 | 44.197 | 26.162 | +0.38% | +0.61% | 2.82x | 15.0 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.8294 | 39.541 | 40.518 | +1.33% | -0.07% | 0.94x | 21.7 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | POL/USD | 0.06872 | 29.643 | 37.264 | +0.70% | +0.21% | 0.14x | 5.8 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | TRIA/USD | 0.00257 | 26.997 | 32.128 | +2.43% | +0.00% | 0.49x | 31.2 | 2026-12-04T06:39:28.494555+00:00 | Not calibrated | WEAK 23/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 87.601 | 0.09956 | +0.94% | 1.49x |
| 2 | CT/USD | 53.380 | 0.1482 | +1.30% | 1.51x |
| 3 | ADA/USD | 53.209 | 0.141157 | +0.54% | 1.35x |
| 4 | PEARL/USD | 53.013 | 1.5939 | +0.78% | 0.71x |
| 5 | PEPE/USD | 52.389 | 3.324e-06 | +0.83% | 0.38x |
| 6 | WIF/USD | 46.843 | 0.1392 | +0.88% | 1.23x |
| 7 | TRUMP/USD | 40.518 | 0.8294 | -0.07% | 0.94x |
| 8 | POL/USD | 37.264 | 0.06872 | +0.21% | 0.14x |
| 9 | SPX/USD | 36.491 | 0.2694 | +0.53% | 1.99x |
| 10 | FLR/USD | 35.289 | 0.004448 | +0.16% | 2.40x |
| 11 | TRIA/USD | 32.128 | 0.00257 | +0.00% | 0.49x |
| 12 | GALA/USD | 26.162 | 0.001335 | +0.61% | 2.82x |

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

- Persisted scans: 2963; predictions: 27080; observations: 1797428.
- Matured sampled outcomes across 1/6/24/48h: 74574; gap abstentions: 29525. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47282387931 · **Generation:** 2963 · **Legacy run:** 47282387931
**Main quote time:** 2026-12-04T06:39:36.620256+00:00 · **Legacy report time:** 2026-12-04T06:40:24.703339+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09956 | 97.24 | +0.94% | 1.49x | STRONG 99/100 | HIGH 61/100 | Watch |
| 2 | CT/USD ⭐ | 0.1482 | 64.96 | +1.30% | 1.51x | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 3 | ADA/USD ⭐ | 0.141157 | 59.37 | +0.54% | 1.35x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | PEARL/USD | 1.5939 | 53.95 | +0.78% | 0.71x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | WIF/USD ⭐ | 0.1392 | 53.52 | +0.88% | 1.23x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 6 | PEPE/USD | 3.324e-06 | 50.34 | +0.83% | 0.38x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | FLR/USD | 0.004448 | 50.07 | +0.16% | 2.40x | STRONG 70/100 | HIGH 60/100 | Watch |
| 8 | SPX/USD ⭐ | 0.2694 | 49.00 | +0.53% | 1.99x | STRONG 75/100 | HIGH 66/100 | Consider small entry |
| 9 | GALA/USD | 0.001335 | 44.20 | +0.61% | 2.82x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 10 | TRUMP/USD ⭐ | 0.8294 | 39.54 | -0.07% | 0.94x | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | POL/USD | 0.06872 | 29.64 | +0.21% | 0.14x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 12 | TRIA/USD | 0.00257 | 27.00 | +0.00% | 0.49x | WEAK 23/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09938 | 99.75 | +2.25% | 3.24x | 55034 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CT/USD ⭐ | 0.1488 | 82.22 | +2.34% | 2.02x | 3278 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 3 | WIF/USD ⭐ | 0.1397 | 75.65 | +2.42% | 2.85x | 2141 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.8298 | 51.96 | +1.96% | 1.06x | 7825 | MODERATE 66/100 | HIGH 68/100 | Watch |
| 5 | SPX/USD ⭐ | 0.2698 | 50.22 | +1.20% | 2.12x | 3312 | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 6 | XDG/USD | 0.0564146 | 48.25 | +1.40% | 1.14x | 21172 | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | ADA/USD ⭐ | 0.141077 | 47.13 | +1.62% | 1.35x | 19485 | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | HBAR/USD | 0.05008 | 44.54 | +1.29% | 1.30x | 18353 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, CT/USD, ADA/USD, WIF/USD, SPX/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
