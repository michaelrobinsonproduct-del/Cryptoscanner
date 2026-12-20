# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T18:38:45.026346+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50663369197
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e54819d7b738d0f604d2932cf514e7b2a5d8fe4 (atomic ledger/results publication)
**Ledger generation:** 4807 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.939 | 92.744 | 97.091 | +8.27% | -0.56% | 0.84x | 5.8 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11466 | 83.311 | 85.607 | +9.74% | +0.70% | 0.42x | 10.5 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.041 | 74.276 | 77.085 | +5.10% | -0.32% | 0.88x | 2.4 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6597 | 69.272 | 71.434 | +9.88% | -0.08% | 0.82x | 12.1 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.9442 | 69.210 | 73.479 | +9.70% | +0.55% | 0.30x | 10.9 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | APR/USD | 0.02272 | 65.725 | 67.467 | +7.52% | +1.06% | 0.30x | 17.5 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.5055 | 46.051 | 44.946 | +2.94% | +0.13% | 1.04x | 20.6 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | GEN/USD | 0.02413 | 34.886 | 33.032 | +0.75% | +0.00% | 1.19x | 8.3 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PONS/USD | 0.155 | 33.693 | 34.342 | +0.78% | -0.26% | 1.06x | 6.5 | 2026-12-20T18:38:37.545280+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.091 | 30.939 | -0.56% | 0.84x |
| 2 | ALGO/USD | 85.607 | 0.11466 | +0.70% | 0.42x |
| 3 | NIGHT/USD | 77.085 | 0.041 | -0.32% | 0.88x |
| 4 | PIEVERSE/USD | 73.479 | 3.9442 | +0.55% | 0.30x |
| 5 | PROS/USD | 71.434 | 0.6597 | -0.08% | 0.82x |
| 6 | APR/USD | 67.467 | 0.02272 | +1.06% | 0.30x |
| 7 | PEARL/USD | 44.946 | 1.5055 | +0.13% | 1.04x |
| 8 | PONS/USD | 34.342 | 0.155 | -0.26% | 1.06x |
| 9 | GEN/USD | 33.032 | 0.02413 | +0.00% | 1.19x |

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

- Persisted scans: 4807; predictions: 47279; observations: 2904567.
- Matured sampled outcomes across 1/6/24/48h: 139654; gap abstentions: 45966. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50663369197 · **Generation:** 4807 · **Legacy run:** 50663369197
**Main quote time:** 2026-12-20T18:38:45.026346+00:00 · **Legacy report time:** 2026-12-20T18:39:26.350680+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.939 | 92.74 | -0.56% | 0.84x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD | 0.11466 | 83.31 | +0.70% | 0.42x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD | 0.041 | 74.28 | -0.32% | 0.88x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | PROS/USD | 0.6597 | 69.27 | -0.08% | 0.82x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 5 | PIEVERSE/USD | 3.9442 | 69.21 | +0.55% | 0.30x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 6 | APR/USD | 0.02272 | 65.73 | +1.06% | 0.30x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 7 | PEARL/USD ⭐ | 1.5055 | 46.05 | +0.13% | 1.04x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 8 | GEN/USD | 0.02413 | 34.89 | +0.00% | 1.19x | WEAK 42/100 | HIGH 67/100 | Watch |
| 9 | PONS/USD | 0.155 | 33.69 | -0.26% | 1.06x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5055 | 60.67 | +0.13% | 1.04x | 5514 | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
