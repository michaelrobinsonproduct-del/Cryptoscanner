# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T16:10:12.700271+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49841086320
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 33bf5575ea0d355b9cdcec0efa675553fbc3c7f2 (atomic ledger/results publication)
**Ledger generation:** 4398 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7875 | 65.448 | 56.717 | +3.89% | -1.25% | 5.37x | 11.4 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | PIEVERSE/USD | 4.5803 | 65.039 | 51.291 | +4.16% | +1.73% | 1.51x | 22.0 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | TAO/USD | 146.2134 | 62.209 | 57.774 | +1.25% | -1.26% | 2.08x | 11.9 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.023721 | 59.601 | 56.778 | +4.60% | -0.36% | 1.46x | 12.6 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | VVV/USD | 23.442 | 58.689 | 57.221 | +1.84% | -1.82% | 2.06x | 9.8 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | MODERATE 59/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.549e-06 | 55.167 | 60.678 | +2.66% | -0.20% | 0.55x | 5.6 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | BASED/USD | 0.05102 | 48.142 | 52.842 | +3.22% | +0.12% | 0.47x | 11.7 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0978 | 38.691 | 43.800 | +1.45% | -0.61% | 0.79x | 20.4 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | POL/USD | 0.05733 | 33.404 | 35.138 | +1.18% | +0.09% | 0.78x | 12.2 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | BAT/USD | 0.05646 | 32.062 | 19.617 | +0.82% | -0.51% | 2.65x | 33.7 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 36/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | XDC/USD | 0.02381 | 28.475 | 34.414 | +1.62% | +0.00% | 0.41x | 16.8 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | FIL/USD | 0.3793 | 27.048 | 34.523 | +1.12% | -0.89% | 0.70x | 10.6 | 2026-12-16T16:10:06.947555+00:00 | Not calibrated | WEAK 14/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 60.678 | 3.549e-06 | -0.20% | 0.55x |
| 2 | TAO/USD | 57.774 | 146.2134 | -1.26% | 2.08x |
| 3 | VVV/USD | 57.221 | 23.442 | -1.82% | 2.06x |
| 4 | SENT/USD | 56.778 | 0.023721 | -0.36% | 1.46x |
| 5 | TRUMP/USD | 56.717 | 0.7875 | -1.25% | 5.37x |
| 6 | BASED/USD | 52.842 | 0.05102 | +0.12% | 0.47x |
| 7 | PIEVERSE/USD | 51.291 | 4.5803 | +1.73% | 1.51x |
| 8 | ENA/USD | 43.800 | 0.0978 | -0.61% | 0.79x |
| 9 | POL/USD | 35.138 | 0.05733 | +0.09% | 0.78x |
| 10 | FIL/USD | 34.523 | 0.3793 | -0.89% | 0.70x |
| 11 | XDC/USD | 34.414 | 0.02381 | +0.00% | 0.41x |
| 12 | BAT/USD | 19.617 | 0.05646 | -0.51% | 2.65x |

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

- Persisted scans: 4398; predictions: 42669; observations: 2658851.
- Matured sampled outcomes across 1/6/24/48h: 125489; gap abstentions: 40039. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49841086320 · **Generation:** 4398 · **Legacy run:** 49841086320
**Main quote time:** 2026-12-16T16:10:12.700271+00:00 · **Legacy report time:** 2026-12-16T16:10:46.568844+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.7875 | 65.45 | -1.25% | 5.37x | MODERATE 58/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | PIEVERSE/USD ⭐ | 4.5803 | 65.04 | +1.73% | 1.51x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 3 | TAO/USD | 146.2134 | 62.21 | -1.26% | 2.08x | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | SENT/USD | 0.023721 | 59.60 | -0.36% | 1.46x | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |
| 5 | VVV/USD | 23.442 | 58.69 | -1.82% | 2.06x | MODERATE 59/100 | HIGH 65/100 | Do nothing |
| 6 | PEPE/USD | 3.549e-06 | 55.17 | -0.20% | 0.55x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | BASED/USD | 0.05102 | 48.14 | +0.12% | 0.47x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 8 | ENA/USD | 0.0978 | 38.69 | -0.61% | 0.79x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | POL/USD | 0.05733 | 33.40 | +0.09% | 0.78x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | BAT/USD | 0.05646 | 32.06 | -0.51% | 2.65x | WEAK 36/100 | EXTREME 85/100 | Do nothing |
| 11 | XDC/USD | 0.02381 | 28.48 | +0.00% | 0.41x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 12 | FIL/USD | 0.3793 | 27.05 | -0.89% | 0.70x | WEAK 14/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.5803 | 79.13 | +1.73% | 1.51x | 3009 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
