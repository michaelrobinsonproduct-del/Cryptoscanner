# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T19:56:30.619399+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48632704915
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3824bf0ee516d126cd40586a8f1f2e73d9e494c0 (atomic ledger/results publication)
**Ledger generation:** 3714 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 592; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09905 | 88.281 | 80.682 | +5.29% | -0.05% | 1.79x | 11.1 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3055 | 75.299 | 71.993 | +7.87% | +0.13% | 1.27x | 16.4 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 3 | APE/USD | 0.05109 | 55.831 | 57.273 | +5.04% | +1.39% | 0.16x | 21.6 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | STRK/USD | 0.04424 | 52.376 | 54.456 | +2.69% | -0.63% | 1.11x | 13.6 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | XPL/USD | 0.02524 | 50.113 | 47.549 | +2.73% | +0.40% | 1.06x | 11.9 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | FET/USD | 0.0893 | 49.097 | 50.294 | +2.76% | +0.00% | 0.88x | 22.5 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00055428 | 30.476 | 26.971 | +1.67% | -2.30% | 3.02x | 32.2 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | WEAK 35/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.29345 | 28.557 | 33.750 | +0.84% | -0.43% | 0.70x | 7.2 | 2026-12-10T19:56:23.475804+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 80.682 | 0.09905 | -0.05% | 1.79x |
| 2 | GRASS/USD | 71.993 | 0.3055 | +0.13% | 1.27x |
| 3 | APE/USD | 57.273 | 0.05109 | +1.39% | 0.16x |
| 4 | STRK/USD | 54.456 | 0.04424 | -0.63% | 1.11x |
| 5 | FET/USD | 50.294 | 0.0893 | +0.00% | 0.88x |
| 6 | XPL/USD | 47.549 | 0.02524 | +0.40% | 1.06x |
| 7 | MORPHO/USD | 33.750 | 1.29345 | -0.43% | 0.70x |
| 8 | AKE/USD | 26.971 | 0.00055428 | -2.30% | 3.02x |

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

- Persisted scans: 3714; predictions: 34945; observations: 2248950.
- Matured sampled outcomes across 1/6/24/48h: 98695; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48632704915 · **Generation:** 3714 · **Legacy run:** 48632704915
**Main quote time:** 2026-12-10T19:56:30.619399+00:00 · **Legacy report time:** 2026-12-10T19:57:08.392460+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09905 | 88.28 | -0.05% | 1.79x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3055 | 75.30 | +0.13% | 1.27x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 3 | APE/USD | 0.05109 | 55.83 | +1.39% | 0.16x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 4 | STRK/USD | 0.04424 | 52.38 | -0.63% | 1.11x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | XPL/USD ⭐ | 0.02524 | 50.11 | +0.40% | 1.06x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 6 | FET/USD | 0.0893 | 49.10 | +0.00% | 0.88x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 7 | AKE/USD | 0.00055428 | 30.48 | -2.30% | 3.02x | WEAK 35/100 | EXTREME 89/100 | Do nothing |
| 8 | MORPHO/USD | 1.29345 | 28.56 | -0.43% | 0.70x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3042 | 67.81 | +0.13% | 1.27x | 1829 | MODERATE 64/100 | HIGH 66/100 | Watch |
| 2 | XPL/USD ⭐ | 0.0252 | 56.83 | +0.40% | 1.06x | 5435 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 3 | LTC/USD | 35.96 | 51.54 | +0.22% | 7.86x | 13292 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** GRASS/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
