# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T14:49:26.438480+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48571503289
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 137585239bb442462148868df4020763fed65b68 (atomic ledger/results publication)
**Ledger generation:** 3689 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05298 | 89.821 | 67.234 | +8.92% | +3.00% | 1.76x | 18.9 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 26.117 | 82.855 | 86.522 | +5.08% | +0.26% | 0.50x | 8.0 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | FET/USD | 0.0928 | 77.622 | 78.121 | +6.79% | +0.65% | 0.62x | 21.6 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | AAVE/USD | 94.53 | 70.966 | 58.620 | +2.02% | +0.11% | 2.18x | 6.3 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.03076 | 69.132 | 59.892 | +11.13% | +2.81% | 0.52x | 39.9 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.099274 | 54.020 | 71.713 | +6.59% | -3.27% | 0.87x | 37.7 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 7 | ENA/USD | 0.1005 | 44.700 | 48.376 | +0.30% | -0.40% | 0.83x | 10.0 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5414 | 44.254 | 47.990 | +0.54% | -0.04% | 0.64x | 1.8 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TIA/USD | 0.2506 | 43.735 | 36.605 | +1.05% | -0.04% | 1.73x | 4.0 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.31289 | 42.569 | 42.855 | +2.36% | +0.08% | 0.93x | 10.9 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | GRASS/USD | 0.2907 | 41.721 | 44.752 | +2.65% | +0.35% | 0.52x | 13.8 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.678e-06 | 40.447 | 39.031 | +0.35% | -0.08% | 1.18x | 5.4 | 2026-12-10T14:49:17.032172+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 86.522 | 26.117 | +0.26% | 0.50x |
| 2 | FET/USD | 78.121 | 0.0928 | +0.65% | 0.62x |
| 3 | CAP/USD | 71.713 | 0.099274 | -3.27% | 0.87x |
| 4 | APE/USD | 67.234 | 0.05298 | +3.00% | 1.76x |
| 5 | FIGHT/USD | 59.892 | 0.03076 | +2.81% | 0.52x |
| 6 | AAVE/USD | 58.620 | 94.53 | +0.11% | 2.18x |
| 7 | ENA/USD | 48.376 | 0.1005 | -0.40% | 0.83x |
| 8 | DOT/USD | 47.990 | 0.5414 | -0.04% | 0.64x |
| 9 | GRASS/USD | 44.752 | 0.2907 | +0.35% | 0.52x |
| 10 | MORPHO/USD | 42.855 | 1.31289 | +0.08% | 0.93x |
| 11 | PEPE/USD | 39.031 | 3.678e-06 | -0.08% | 1.18x |
| 12 | TIA/USD | 36.605 | 0.2506 | -0.04% | 1.73x |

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

- Persisted scans: 3689; predictions: 34654; observations: 2234235.
- Matured sampled outcomes across 1/6/24/48h: 97732; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48571503289 · **Generation:** 3689 · **Legacy run:** 48571503289
**Main quote time:** 2026-12-10T14:49:26.438480+00:00 · **Legacy report time:** 2026-12-10T14:50:06.750599+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05298 | 89.82 | +3.00% | 1.76x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 26.117 | 82.85 | +0.26% | 0.50x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 3 | FET/USD | 0.0928 | 77.62 | +0.65% | 0.62x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 4 | AAVE/USD | 94.53 | 70.97 | +0.11% | 2.18x | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | FIGHT/USD | 0.03076 | 69.13 | +2.81% | 0.52x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 6 | CAP/USD | 0.099274 | 54.02 | -3.27% | 0.87x | WEAK 17/100 | VERY_HIGH 84/100 | Do nothing |
| 7 | ENA/USD | 0.1005 | 44.70 | -0.40% | 0.83x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 8 | DOT/USD | 0.5414 | 44.25 | -0.04% | 0.64x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TIA/USD | 0.2506 | 43.74 | -0.04% | 1.73x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 10 | MORPHO/USD ⭐ | 1.31289 | 42.57 | +0.08% | 0.93x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 11 | GRASS/USD ⭐ | 0.2907 | 41.72 | +0.35% | 0.52x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 12 | PEPE/USD | 3.678e-06 | 40.45 | -0.08% | 1.18x | WEAK 30/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05304 | 75.23 | +0.44% | 1.73x | 5570 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 2 | MORPHO/USD ⭐ | 1.3129 | 54.07 | +0.11% | 1.11x | 3060 | MODERATE 62/100 | HIGH 67/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.2907 | 46.18 | +0.28% | 1.07x | 1370 | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** APE/USD, MORPHO/USD, GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
