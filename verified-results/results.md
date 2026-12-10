# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T18:40:21.832036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48617807713
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** daf61376232b5fb3c8dddcdfb2e8b708a62ec51d (atomic ledger/results publication)
**Ledger generation:** 3707 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.098434 | 82.257 | 82.427 | +5.69% | -0.22% | 1.09x | 0.1 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XPL/USD | 0.02515 | 61.930 | 48.228 | +2.36% | +1.86% | 1.44x | 4.0 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09658 | 60.703 | 63.332 | +2.67% | +0.02% | 0.73x | 6.2 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | FET/USD | 0.0896 | 51.365 | 53.622 | +3.11% | -0.55% | 1.05x | 22.3 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.04454 | 50.464 | 60.902 | +3.39% | -1.02% | 0.47x | 11.3 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 25/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | AZTEC/USD | 0.008958 | 42.210 | 42.185 | +2.68% | -0.09% | 1.05x | 14.5 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | GRASS/USD | 0.2964 | 40.038 | 55.692 | +4.66% | -1.53% | 0.20x | 23.7 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.461 | 38.984 | 35.547 | +1.56% | +0.14% | 1.27x | 16.5 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TRUST/USD | 0.07743 | 33.488 | 29.193 | +0.69% | -0.91% | 1.88x | 23.3 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.76926 | 33.212 | 34.470 | +0.62% | -0.15% | 0.95x | 28.1 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | PIEVERSE/USD | 4.4028 | 32.789 | 35.399 | +1.61% | -0.51% | 0.99x | 16.9 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | JTO/USD | 0.15839 | 32.566 | 48.028 | +3.12% | -1.44% | 0.17x | 9.5 | 2026-12-10T18:40:12.693907+00:00 | Not calibrated | WEAK 21/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 82.427 | 0.098434 | -0.22% | 1.09x |
| 2 | ALGO/USD | 63.332 | 0.09658 | +0.02% | 0.73x |
| 3 | STRK/USD | 60.902 | 0.04454 | -1.02% | 0.47x |
| 4 | GRASS/USD | 55.692 | 0.2964 | -1.53% | 0.20x |
| 5 | FET/USD | 53.622 | 0.0896 | -0.55% | 1.05x |
| 6 | XPL/USD | 48.228 | 0.02515 | +1.86% | 1.44x |
| 7 | JTO/USD | 48.028 | 0.15839 | -1.44% | 0.17x |
| 8 | AZTEC/USD | 42.185 | 0.008958 | -0.09% | 1.05x |
| 9 | PEARL/USD | 35.547 | 1.461 | +0.14% | 1.27x |
| 10 | PIEVERSE/USD | 35.399 | 4.4028 | -0.51% | 0.99x |
| 11 | DGAI/USD | 34.470 | 0.76926 | -0.15% | 0.95x |
| 12 | TRUST/USD | 29.193 | 0.07743 | -0.91% | 1.88x |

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

- Persisted scans: 3707; predictions: 34869; observations: 2244811.
- Matured sampled outcomes across 1/6/24/48h: 98380; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 650 (sampled only; not a success-rate estimate).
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

**Writer:** 48617807713 · **Generation:** 3707 · **Legacy run:** 48617807713
**Main quote time:** 2026-12-10T18:40:21.832036+00:00 · **Legacy report time:** 2026-12-10T18:41:12.132105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.098434 | 82.26 | -0.22% | 1.09x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | XPL/USD ⭐ | 0.02515 | 61.93 | +1.86% | 1.44x | STRONG 86/100 | HIGH 60/100 | Watch |
| 3 | ALGO/USD | 0.09658 | 60.70 | +0.02% | 0.73x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | FET/USD | 0.0896 | 51.36 | -0.55% | 1.05x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | STRK/USD | 0.04454 | 50.46 | -1.02% | 0.47x | WEAK 25/100 | EXTREME 86/100 | Do nothing |
| 6 | AZTEC/USD | 0.008958 | 42.21 | -0.09% | 1.05x | WEAK 26/100 | EXTREME 86/100 | Do nothing |
| 7 | GRASS/USD | 0.2964 | 40.04 | -1.53% | 0.20x | WEAK 15/100 | EXTREME 97/100 | Do nothing |
| 8 | PEARL/USD ⭐ | 1.461 | 38.98 | +0.14% | 1.27x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 9 | TRUST/USD | 0.07743 | 33.49 | -0.91% | 1.88x | WEAK 27/100 | VERY_HIGH 78/100 | Do nothing |
| 10 | DGAI/USD | 0.76926 | 33.21 | -0.15% | 0.95x | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | PIEVERSE/USD | 4.4028 | 32.79 | -0.51% | 0.99x | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | JTO/USD | 0.15839 | 32.57 | -1.44% | 0.17x | WEAK 21/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02517 | 60.85 | +1.86% | 1.44x | 5065 | STRONG 85/100 | HIGH 60/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.4607 | 43.68 | +0.14% | 1.27x | 4115 | MODERATE 52/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XPL/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
