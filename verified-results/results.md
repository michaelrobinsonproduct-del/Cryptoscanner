# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:17:34.998596+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49370079594
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db89e3ed707d486b1ba125d77d3b70f7d187f259 (atomic ledger/results publication)
**Ledger generation:** 4148 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.68 | 67.873 | 63.858 | +1.65% | +0.02% | 1.39x | 2.5 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CRO/USD | 0.03685 | 67.730 | 68.743 | +11.77% | -0.89% | 1.34x | 19.0 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04171 | 67.537 | 73.079 | +8.59% | +0.26% | 0.31x | 26.3 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | BAT/USD | 0.0602 | 65.584 | 65.186 | +5.93% | +0.47% | 0.81x | 16.6 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TAO/USD | 150.2407 | 64.705 | 59.716 | +1.33% | +0.24% | 1.38x | 9.2 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7655 | 59.628 | 53.770 | +4.48% | -0.91% | 2.04x | 22.3 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.11 | 54.646 | 61.713 | +1.07% | -0.37% | 0.48x | 1.6 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.278127 | 41.320 | 42.187 | +0.70% | +0.11% | 0.86x | 0.5 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.03877 | 37.801 | 35.466 | +2.51% | +1.53% | 0.47x | 30.9 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.101 | 36.041 | 37.748 | +0.30% | -0.10% | 0.88x | 9.9 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | WEAK 23/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ALGO/USD | 0.09332 | 35.892 | 38.904 | +0.40% | +1.09% | 0.15x | 11.8 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ARB/USD | 0.1006 | 32.931 | 39.194 | +1.93% | -0.30% | 0.52x | 19.9 | 2026-12-14T19:17:26.775121+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.079 | 0.04171 | +0.26% | 0.31x |
| 2 | CRO/USD | 68.743 | 0.03685 | -0.89% | 1.34x |
| 3 | BAT/USD | 65.186 | 0.0602 | +0.47% | 0.81x |
| 4 | LTC/USD | 63.858 | 40.68 | +0.02% | 1.39x |
| 5 | HYPE/USD | 61.713 | 62.11 | -0.37% | 0.48x |
| 6 | TAO/USD | 59.716 | 150.2407 | +0.24% | 1.38x |
| 7 | TRUMP/USD | 53.770 | 0.7655 | -0.91% | 2.04x |
| 8 | TRX/USD | 42.187 | 0.278127 | +0.11% | 0.86x |
| 9 | ARB/USD | 39.194 | 0.1006 | -0.30% | 0.52x |
| 10 | ALGO/USD | 38.904 | 0.09332 | +1.09% | 0.15x |
| 11 | ENA/USD | 37.748 | 0.101 | -0.10% | 0.88x |
| 12 | FIGHT/USD | 35.466 | 0.03877 | +1.53% | 0.47x |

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

- Persisted scans: 4148; predictions: 39941; observations: 2509446.
- Matured sampled outcomes across 1/6/24/48h: 118661; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49370079594 · **Generation:** 4148 · **Legacy run:** 49370079594
**Main quote time:** 2026-12-14T19:17:34.998596+00:00 · **Legacy report time:** 2026-12-14T19:17:59.440244+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 40.68 | 67.87 | +0.02% | 1.39x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 2 | CRO/USD | 0.03685 | 67.73 | -0.89% | 1.34x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 3 | STRK/USD | 0.04171 | 67.54 | +0.26% | 0.31x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 4 | BAT/USD | 0.0602 | 65.58 | +0.47% | 0.81x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 5 | TAO/USD ⭐ | 150.2407 | 64.70 | +0.24% | 1.38x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | TRUMP/USD | 0.7655 | 59.63 | -0.91% | 2.04x | MODERATE 50/100 | VERY_HIGH 78/100 | Watch |
| 7 | HYPE/USD | 62.11 | 54.65 | -0.37% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.278127 | 41.32 | +0.11% | 0.86x | WEAK 41/100 | HIGH 62/100 | Watch |
| 9 | FIGHT/USD | 0.03877 | 37.80 | +1.53% | 0.47x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 10 | ENA/USD | 0.101 | 36.04 | -0.10% | 0.88x | WEAK 23/100 | HIGH 68/100 | Do nothing |
| 11 | ALGO/USD | 0.09332 | 35.89 | +1.09% | 0.15x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 12 | ARB/USD | 0.1006 | 32.93 | -0.30% | 0.52x | WEAK 16/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.2407 | 61.26 | +0.24% | 1.38x | 10152 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
