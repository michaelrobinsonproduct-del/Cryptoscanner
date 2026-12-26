# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T00:45:53.107038+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51872143373
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d050fdd084c2c0aed46e1f90acb1deb38e2c1c36 (atomic ledger/results publication)
**Ledger generation:** 5425 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 175.1162 | 68.565 | 48.081 | +0.80% | +1.10% | 3.55x | 7.0 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03797 | 54.805 | 40.594 | +0.45% | -0.16% | 3.19x | 2.6 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1317 | 53.867 | 42.506 | +1.39% | +0.84% | 1.71x | 15.2 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08967 | 49.539 | 46.947 | +1.08% | +0.98% | 0.77x | 1.1 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.943e-06 | 47.023 | 38.888 | +0.66% | +0.46% | 1.58x | 5.1 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2633 | 38.809 | 35.053 | +1.04% | +0.65% | 1.05x | 11.4 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ICP/USD | 1.483 | 34.318 | 30.913 | +0.61% | +0.68% | 1.00x | 13.5 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | INJ/USD | 5.278 | 34.291 | 33.327 | +0.46% | +0.13% | 1.03x | 7.6 | 2026-12-26T00:45:45.534642+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 48.081 | 175.1162 | +1.10% | 3.55x |
| 2 | CC/USD | 46.947 | 0.08967 | +0.98% | 0.77x |
| 3 | ENA/USD | 42.506 | 0.1317 | +0.84% | 1.71x |
| 4 | NIGHT/USD | 40.594 | 0.03797 | -0.16% | 3.19x |
| 5 | PEPE/USD | 38.888 | 3.943e-06 | +0.46% | 1.58x |
| 6 | WLD/USD | 35.053 | 0.2633 | +0.65% | 1.05x |
| 7 | INJ/USD | 33.327 | 5.278 | +0.13% | 1.03x |
| 8 | ICP/USD | 30.913 | 1.483 | +0.68% | 1.00x |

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

- Persisted scans: 5425; predictions: 52754; observations: 3276085.
- Matured sampled outcomes across 1/6/24/48h: 157732; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51872143373 · **Generation:** 5425 · **Legacy run:** 51872143373
**Main quote time:** 2026-12-26T00:45:53.107038+00:00 · **Legacy report time:** 2026-12-26T00:46:19.301815+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 175.1162 | 68.57 | +1.10% | 3.55x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03797 | 54.81 | -0.16% | 3.19x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1317 | 53.87 | +0.84% | 1.71x | STRONG 77/100 | HIGH 61/100 | Consider small entry |
| 4 | CC/USD | 0.08967 | 49.54 | +0.98% | 0.77x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.943e-06 | 47.02 | +0.46% | 1.58x | STRONG 79/100 | HIGH 55/100 | Consider small entry |
| 6 | WLD/USD ⭐ | 0.2633 | 38.81 | +0.65% | 1.05x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 7 | ICP/USD | 1.483 | 34.32 | +0.68% | 1.00x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 8 | INJ/USD ⭐ | 5.278 | 34.29 | +0.13% | 1.03x | MODERATE 52/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD | 0.07228 | 65.30 | +2.93% | 2.05x | 4612 | STRONG 73/100 | VERY_HIGH 82/100 | Watch |
| 2 | TAO/USD ⭐ | 175.2168 | 53.18 | +1.10% | 3.55x | 6679 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 812.54 | 50.36 | +0.65% | 1.52x | 31357 | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1316 | 49.33 | +0.84% | 1.71x | 4436 | STRONG 75/100 | HIGH 61/100 | Consider small entry |
| 5 | XLM/USD | 0.118874 | 48.60 | +0.48% | 1.98x | 6637 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.942e-06 | 47.36 | +0.46% | 1.58x | 2963 | STRONG 79/100 | HIGH 55/100 | Consider small entry |
| 7 | WLD/USD ⭐ | 0.2633 | 35.11 | +0.65% | 1.05x | 2211 | MODERATE 63/100 | HIGH 67/100 | Watch |
| 8 | INJ/USD ⭐ | 5.273 | 30.64 | +0.13% | 1.03x | 2378 | MODERATE 50/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TAO/USD, ENA/USD, PEPE/USD, WLD/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
