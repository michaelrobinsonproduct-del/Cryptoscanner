# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T17:52:36.805536+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50658532090
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 39fd50daead8f1788157f32c74dd9d8ba71207b8 (atomic ledger/results publication)
**Ledger generation:** 4803 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11278 | 89.337 | 86.046 | +7.94% | -0.40% | 1.53x | 7.1 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 30.267 | 84.484 | 92.320 | +5.92% | -1.80% | 1.12x | 8.3 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.0411 | 75.767 | 73.914 | +5.36% | -0.27% | 1.32x | 12.2 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.12653 | 74.141 | 69.311 | +11.62% | -2.03% | 5.16x | 27.6 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 3.9173 | 69.232 | 74.226 | +8.95% | +0.60% | 0.20x | 9.4 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | LINK/USD | 7.95628 | 65.362 | 51.339 | +0.69% | -0.05% | 2.43x | 3.4 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 44.28 | 65.087 | 60.092 | +1.05% | +0.29% | 1.35x | 4.5 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PROS/USD | 0.651 | 61.632 | 69.710 | +8.43% | -0.14% | 0.26x | 15.4 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4936 | 42.650 | 42.222 | +2.13% | +0.26% | 0.92x | 14.8 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | PONS/USD | 0.158 | 39.940 | 48.092 | +2.73% | -1.62% | 1.00x | 6.3 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 11 | ARB/USD | 0.1122 | 38.704 | 45.248 | +1.72% | -0.18% | 0.43x | 8.9 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | MORPHO/USD | 1.74988 | 33.025 | 40.405 | +2.00% | -0.25% | 0.39x | 11.0 | 2026-12-20T17:52:30.526593+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.320 | 30.267 | -1.80% | 1.12x |
| 2 | ALGO/USD | 86.046 | 0.11278 | -0.40% | 1.53x |
| 3 | PIEVERSE/USD | 74.226 | 3.9173 | +0.60% | 0.20x |
| 4 | NIGHT/USD | 73.914 | 0.0411 | -0.27% | 1.32x |
| 5 | PROS/USD | 69.710 | 0.651 | -0.14% | 0.26x |
| 6 | USELESS/USD | 69.311 | 0.12653 | -2.03% | 5.16x |
| 7 | LTC/USD | 60.092 | 44.28 | +0.29% | 1.35x |
| 8 | LINK/USD | 51.339 | 7.95628 | -0.05% | 2.43x |
| 9 | PONS/USD | 48.092 | 0.158 | -1.62% | 1.00x |
| 10 | ARB/USD | 45.248 | 0.1122 | -0.18% | 0.43x |
| 11 | PEARL/USD | 42.222 | 1.4936 | +0.26% | 0.92x |
| 12 | MORPHO/USD | 40.405 | 1.74988 | -0.25% | 0.39x |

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

- Persisted scans: 4803; predictions: 47243; observations: 2902155.
- Matured sampled outcomes across 1/6/24/48h: 139539; gap abstentions: 45930. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50658532090 · **Generation:** 4803 · **Legacy run:** 50658532090
**Main quote time:** 2026-12-20T17:52:36.805536+00:00 · **Legacy report time:** 2026-12-20T17:53:18.698022+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11278 | 89.34 | -0.40% | 1.53x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 30.267 | 84.48 | -1.80% | 1.12x | MODERATE 52/100 | VERY_HIGH 72/100 | Do nothing |
| 3 | NIGHT/USD | 0.0411 | 75.77 | -0.27% | 1.32x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 4 | USELESS/USD | 0.12653 | 74.14 | -2.03% | 5.16x | MODERATE 57/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | PIEVERSE/USD | 3.9173 | 69.23 | +0.60% | 0.20x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 6 | LINK/USD | 7.95628 | 65.36 | -0.05% | 2.43x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD ⭐ | 44.28 | 65.09 | +0.29% | 1.35x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | PROS/USD | 0.651 | 61.63 | -0.14% | 0.26x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 9 | PEARL/USD | 1.4936 | 42.65 | +0.26% | 0.92x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 10 | PONS/USD | 0.158 | 39.94 | -1.62% | 1.00x | WEAK 25/100 | VERY_HIGH 77/100 | Do nothing |
| 11 | ARB/USD | 0.1122 | 38.70 | -0.18% | 0.43x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | MORPHO/USD | 1.74988 | 33.03 | -0.25% | 0.39x | WEAK 17/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.33 | 59.23 | +0.29% | 1.35x | 12399 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
