# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T01:16:43.979036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51875487114
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 00425081f2d3b25ff5c202cf3a0922a6a32bcd8b (atomic ledger/results publication)
**Ledger generation:** 5427 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 412.59 | 52.375 | 55.604 | +0.48% | +0.32% | 0.52x | 5.6 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 814.67 | 51.568 | 56.246 | +0.47% | -0.29% | 0.68x | 4.1 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | INJ/USD | 5.276 | 46.510 | 33.214 | +0.42% | -0.34% | 4.12x | 7.6 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TAO/USD | 175.7884 | 46.286 | 50.179 | +1.19% | +0.17% | 0.53x | 9.3 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CAP/USD | 0.107075 | 45.214 | 50.569 | +2.19% | +0.29% | 0.32x | 6.2 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.08929 | 44.374 | 38.882 | +0.65% | -0.95% | 2.02x | 12.3 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.951e-06 | 40.705 | 39.025 | +0.87% | -0.05% | 1.19x | 7.6 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.70759 | 34.364 | 35.197 | +0.33% | -0.16% | 1.00x | 20.8 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03801 | 32.625 | 41.270 | +0.56% | -0.26% | 0.27x | 2.6 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.131 | 32.263 | 38.524 | +0.85% | -0.38% | 0.56x | 15.3 | 2026-12-26T01:16:36.821591+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 56.246 | 814.67 | -0.29% | 0.68x |
| 2 | XMR/USD | 55.604 | 412.59 | +0.32% | 0.52x |
| 3 | CAP/USD | 50.569 | 0.107075 | +0.29% | 0.32x |
| 4 | TAO/USD | 50.179 | 175.7884 | +0.17% | 0.53x |
| 5 | NIGHT/USD | 41.270 | 0.03801 | -0.26% | 0.27x |
| 6 | PEPE/USD | 39.025 | 3.951e-06 | -0.05% | 1.19x |
| 7 | CC/USD | 38.882 | 0.08929 | -0.95% | 2.02x |
| 8 | ENA/USD | 38.524 | 0.131 | -0.38% | 0.56x |
| 9 | DGAI/USD | 35.197 | 0.70759 | -0.16% | 1.00x |
| 10 | INJ/USD | 33.214 | 5.276 | -0.34% | 4.12x |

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

- Persisted scans: 5427; predictions: 52775; observations: 3277291.
- Matured sampled outcomes across 1/6/24/48h: 157812; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51875487114 · **Generation:** 5427 · **Legacy run:** 51875487114
**Main quote time:** 2026-12-26T01:16:43.979036+00:00 · **Legacy report time:** 2026-12-26T01:17:13.165564+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 412.59 | 52.38 | +0.32% | 0.52x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 814.67 | 51.57 | -0.29% | 0.68x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | INJ/USD | 5.276 | 46.51 | -0.34% | 4.12x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 4 | TAO/USD | 175.7884 | 46.29 | +0.17% | 0.53x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 5 | CAP/USD | 0.107075 | 45.21 | +0.29% | 0.32x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD | 0.08929 | 44.37 | -0.95% | 2.02x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 7 | PEPE/USD | 3.951e-06 | 40.71 | -0.05% | 1.19x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | DGAI/USD | 0.70759 | 34.36 | -0.16% | 1.00x | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | NIGHT/USD | 0.03801 | 32.62 | -0.26% | 0.27x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ENA/USD | 0.131 | 32.26 | -0.38% | 0.56x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.13178 | 47.20 | +0.38% | 10.93x | 4126 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD | 0.10898 | 43.88 | +0.63% | 1.59x | 7229 | MODERATE 67/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
