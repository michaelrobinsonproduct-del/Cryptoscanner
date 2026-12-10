# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T22:19:11.499864+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48660242849
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2b42bafdafcb9565b34a6e5179ddf7d50f0e0386 (atomic ledger/results publication)
**Ledger generation:** 3726 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09963 | 77.192 | 89.581 | +5.91% | -1.00% | 0.26x | 13.0 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | CAP/USD | 0.100043 | 76.388 | 82.475 | +7.42% | -0.41% | 0.60x | 5.6 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3118 | 69.628 | 73.313 | +10.10% | +0.36% | 0.45x | 16.0 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | FET/USD | 0.0886 | 60.554 | 48.917 | +1.96% | -0.67% | 4.18x | 11.3 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 5 | APE/USD | 0.051 | 54.809 | 61.811 | +4.85% | -1.55% | 1.07x | 9.8 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | LTC/USD | 36.14 | 51.524 | 58.295 | +0.67% | -0.52% | 0.58x | 2.8 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4679 | 34.767 | 36.650 | +2.04% | +0.14% | 0.74x | 20.5 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | LCX/USD | 0.0266 | 31.473 | 45.173 | +2.31% | -0.89% | 0.08x | 3.8 | 2026-12-10T22:19:06.410436+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.581 | 0.09963 | -1.00% | 0.26x |
| 2 | CAP/USD | 82.475 | 0.100043 | -0.41% | 0.60x |
| 3 | GRASS/USD | 73.313 | 0.3118 | +0.36% | 0.45x |
| 4 | APE/USD | 61.811 | 0.051 | -1.55% | 1.07x |
| 5 | LTC/USD | 58.295 | 36.14 | -0.52% | 0.58x |
| 6 | FET/USD | 48.917 | 0.0886 | -0.67% | 4.18x |
| 7 | LCX/USD | 45.173 | 0.0266 | -0.89% | 0.08x |
| 8 | PEARL/USD | 36.650 | 1.4679 | +0.14% | 0.74x |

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

- Persisted scans: 3726; predictions: 35043; observations: 2256083.
- Matured sampled outcomes across 1/6/24/48h: 99299; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48660242849 · **Generation:** 3726 · **Legacy run:** 48660242849
**Main quote time:** 2026-12-10T22:19:11.499864+00:00 · **Legacy report time:** 2026-12-10T22:19:44.972243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09963 | 77.19 | -1.00% | 0.26x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 2 | CAP/USD | 0.100043 | 76.39 | -0.41% | 0.60x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | GRASS/USD | 0.3118 | 69.63 | +0.36% | 0.45x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | FET/USD | 0.0886 | 60.55 | -0.67% | 4.18x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 5 | APE/USD | 0.051 | 54.81 | -1.55% | 1.07x | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | LTC/USD | 36.14 | 51.52 | -0.52% | 0.58x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PEARL/USD | 1.4679 | 34.77 | +0.14% | 0.74x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 8 | LCX/USD | 0.0266 | 31.47 | -0.89% | 0.08x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
