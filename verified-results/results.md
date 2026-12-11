# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T04:50:31.801730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48715493808
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2155e0ee23bcefc3b8e89051dee029d5af95e29a (atomic ledger/results publication)
**Ledger generation:** 3759 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09982 | 66.816 | 74.126 | +3.38% | -0.88% | 0.71x | 9.0 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12075 | 65.453 | 69.800 | +2.95% | -1.46% | 1.30x | 4.5 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 43/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | XDG/USD | 0.0473593 | 61.764 | 49.035 | +0.99% | -0.45% | 3.34x | 0.0 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 349.72 | 61.545 | 54.401 | +1.82% | -0.15% | 1.79x | 19.4 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78264 | 55.680 | 56.579 | +0.30% | -0.31% | 1.07x | 1.0 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04302 | 54.943 | 52.020 | +2.09% | +0.35% | 1.12x | 9.3 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 36.43 | 53.345 | 60.026 | +1.11% | -0.74% | 0.70x | 5.5 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.102616 | 52.781 | 53.646 | +2.30% | -0.46% | 1.15x | 3.7 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0415 | 52.099 | 52.232 | +0.65% | -0.24% | 1.11x | 2.4 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | FET/USD | 0.0889 | 49.888 | 50.640 | +3.01% | -0.67% | 1.26x | 22.6 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5761 | 44.879 | 56.495 | +1.03% | -0.45% | 0.06x | 1.7 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.125359 | 41.573 | 46.316 | +0.87% | -0.61% | 0.83x | 1.0 | 2026-12-11T04:50:25.019364+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 74.126 | 0.09982 | -0.88% | 0.71x |
| 2 | XLM/USD | 69.800 | 0.12075 | -1.46% | 1.30x |
| 3 | LTC/USD | 60.026 | 36.43 | -0.74% | 0.70x |
| 4 | XRP/USD | 56.579 | 0.78264 | -0.31% | 1.07x |
| 5 | SUI/USD | 56.495 | 0.5761 | -0.45% | 0.06x |
| 6 | XMR/USD | 54.401 | 349.72 | -0.15% | 1.79x |
| 7 | CAP/USD | 53.646 | 0.102616 | -0.46% | 1.15x |
| 8 | NIGHT/USD | 52.232 | 0.0415 | -0.24% | 1.11x |
| 9 | STRK/USD | 52.020 | 0.04302 | +0.35% | 1.12x |
| 10 | FET/USD | 50.640 | 0.0889 | -0.67% | 1.26x |
| 11 | XDG/USD | 49.035 | 0.0473593 | -0.45% | 3.34x |
| 12 | ADA/USD | 46.316 | 0.125359 | -0.61% | 0.83x |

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

- Persisted scans: 3759; predictions: 35362; observations: 2275709.
- Matured sampled outcomes across 1/6/24/48h: 100583; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 684 (sampled only; not a success-rate estimate).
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

**Writer:** 48715493808 · **Generation:** 3759 · **Legacy run:** 48715493808
**Main quote time:** 2026-12-11T04:50:31.801730+00:00 · **Legacy report time:** 2026-12-11T04:51:19.654387+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09982 | 66.82 | -0.88% | 0.71x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 2 | XLM/USD | 0.12075 | 65.45 | -1.46% | 1.30x | WEAK 43/100 | HIGH 65/100 | Do nothing |
| 3 | XDG/USD | 0.0473593 | 61.76 | -0.45% | 3.34x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 349.72 | 61.55 | -0.15% | 1.79x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 5 | XRP/USD | 0.78264 | 55.68 | -0.31% | 1.07x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | STRK/USD ⭐ | 0.04302 | 54.94 | +0.35% | 1.12x | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 36.43 | 53.35 | -0.74% | 0.70x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CAP/USD | 0.102616 | 52.78 | -0.46% | 1.15x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.0415 | 52.10 | -0.24% | 1.11x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | FET/USD | 0.0889 | 49.89 | -0.67% | 1.26x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | SUI/USD | 0.5761 | 44.88 | -0.45% | 0.06x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.125359 | 41.57 | -0.61% | 0.83x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 0.67 | 60.21 | +0.10% | 1.52x | 1513 | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04301 | 55.53 | +0.35% | 1.12x | 7689 | MODERATE 68/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
