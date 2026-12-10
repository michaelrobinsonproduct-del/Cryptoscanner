# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T06:18:53.305622+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48485764848
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b2661ba083a2435b49c7beff7f1ea9d7aa3d2ede (atomic ledger/results publication)
**Ledger generation:** 3641 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRN/USD | 0.126764 | 74.752 | 82.712 | +11.29% | -3.85% | 2.13x | 20.9 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | TAO/USD | 151.8813 | 60.958 | 60.923 | +1.17% | +0.28% | 0.87x | 4.5 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 25.35 | 57.091 | 63.435 | +1.99% | +0.12% | 0.30x | 2.4 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 36.03 | 49.640 | 56.146 | +0.36% | +0.19% | 0.25x | 2.8 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7716 | 47.234 | 35.029 | +0.67% | +0.03% | 2.21x | 7.8 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.0794 | 41.519 | 49.801 | +3.25% | -0.37% | 0.36x | 30.3 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.543 | 39.582 | 48.276 | +0.84% | -0.17% | 0.21x | 5.5 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUSHI/USD | 0.1299 | 38.553 | 47.343 | +3.42% | -0.15% | 0.20x | 15.4 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | FET/USD | 0.0877 | 37.964 | 40.838 | +0.92% | -0.11% | 0.77x | 22.9 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.003398 | 34.965 | 41.938 | +1.43% | +0.33% | 0.14x | 2.9 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | POL/USD | 0.06285 | 32.535 | 33.419 | +0.59% | +0.16% | 0.83x | 8.0 | 2026-12-10T06:18:46.546143+00:00 | Not calibrated | WEAK 36/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 82.712 | 0.126764 | -3.85% | 2.13x |
| 2 | VVV/USD | 63.435 | 25.35 | +0.12% | 0.30x |
| 3 | TAO/USD | 60.923 | 151.8813 | +0.28% | 0.87x |
| 4 | LTC/USD | 56.146 | 36.03 | +0.19% | 0.25x |
| 5 | TRUST/USD | 49.801 | 0.0794 | -0.37% | 0.36x |
| 6 | DOT/USD | 48.276 | 0.543 | -0.17% | 0.21x |
| 7 | SUSHI/USD | 47.343 | 0.1299 | -0.15% | 0.20x |
| 8 | PENGU/USD | 41.938 | 0.003398 | +0.33% | 0.14x |
| 9 | FET/USD | 40.838 | 0.0877 | -0.11% | 0.77x |
| 10 | TRUMP/USD | 35.029 | 0.7716 | +0.03% | 2.21x |
| 11 | POL/USD | 33.419 | 0.06285 | +0.16% | 0.83x |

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

- Persisted scans: 3641; predictions: 34249; observations: 2205884.
- Matured sampled outcomes across 1/6/24/48h: 96423; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48485764848 · **Generation:** 3641 · **Legacy run:** 48485764848
**Main quote time:** 2026-12-10T06:18:53.305622+00:00 · **Legacy report time:** 2026-12-10T06:19:21.087804+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.126764 | 74.75 | -3.85% | 2.13x | MODERATE 57/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | TAO/USD | 151.8813 | 60.96 | +0.28% | 0.87x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 25.35 | 57.09 | +0.12% | 0.30x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 36.03 | 49.64 | +0.19% | 0.25x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUMP/USD | 0.7716 | 47.23 | +0.03% | 2.21x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 6 | TRUST/USD | 0.0794 | 41.52 | -0.37% | 0.36x | WEAK 16/100 | EXTREME 88/100 | Do nothing |
| 7 | DOT/USD | 0.543 | 39.58 | -0.17% | 0.21x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUSHI/USD | 0.1299 | 38.55 | -0.15% | 0.20x | WEAK 19/100 | EXTREME 94/100 | Do nothing |
| 9 | FET/USD | 0.0877 | 37.96 | -0.11% | 0.77x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | PENGU/USD | 0.003398 | 34.96 | +0.33% | 0.14x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 11 | POL/USD | 0.06285 | 32.53 | +0.16% | 0.83x | WEAK 36/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00055312 | 49.04 | +1.57% | 1.94x | 5266 | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
