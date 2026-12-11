# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T18:46:21.120749+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48849696633
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d357cf13892827f4438bc999d40ae6dbbfe8dbd3 (atomic ledger/results publication)
**Ledger generation:** 3821 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.15 | 104.399 | 97.507 | +11.43% | -0.20% | 1.79x | 5.0 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10104 | 76.940 | 84.012 | +4.64% | -1.33% | 0.96x | 6.9 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 3 | XLM/USD | 0.122511 | 73.859 | 79.411 | +4.45% | +0.10% | 0.40x | 4.7 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.3263 | 71.279 | 73.979 | +7.37% | -0.52% | 0.99x | 21.6 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | APE/USD | 0.05392 | 71.084 | 60.412 | +5.79% | -0.87% | 6.36x | 22.3 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | XDG/USD | 0.0472035 | 70.626 | 55.193 | +0.66% | +0.09% | 3.44x | 0.2 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SENT/USD | 0.025916 | 66.073 | 72.800 | +11.66% | -0.82% | 0.74x | 6.6 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5806 | 64.667 | 66.044 | +1.82% | -0.22% | 0.97x | 3.4 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.03373 | 58.362 | 63.470 | +7.63% | +0.45% | 0.27x | 32.5 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.747 | 50.743 | 36.900 | +0.47% | -0.23% | 6.42x | 5.6 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDC/USD | 0.024 | 50.395 | 36.849 | +1.05% | -0.29% | 4.67x | 4.2 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | AUD/USD | 0.65211 | 49.340 | 41.342 | +0.48% | +0.06% | 1.77x | 2.3 | 2026-12-11T18:46:12.813013+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.507 | 40.15 | -0.20% | 1.79x |
| 2 | ALGO/USD | 84.012 | 0.10104 | -1.33% | 0.96x |
| 3 | XLM/USD | 79.411 | 0.122511 | +0.10% | 0.40x |
| 4 | GRASS/USD | 73.979 | 0.3263 | -0.52% | 0.99x |
| 5 | SENT/USD | 72.800 | 0.025916 | -0.82% | 0.74x |
| 6 | SUI/USD | 66.044 | 0.5806 | -0.22% | 0.97x |
| 7 | FIGHT/USD | 63.470 | 0.03373 | +0.45% | 0.27x |
| 8 | APE/USD | 60.412 | 0.05392 | -0.87% | 6.36x |
| 9 | XDG/USD | 55.193 | 0.0472035 | +0.09% | 3.44x |
| 10 | AUD/USD | 41.342 | 0.65211 | +0.06% | 1.77x |
| 11 | UNI/USD | 36.900 | 3.747 | -0.23% | 6.42x |
| 12 | XDC/USD | 36.849 | 0.024 | -0.29% | 4.67x |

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

- Persisted scans: 3821; predictions: 36103; observations: 2312733.
- Matured sampled outcomes across 1/6/24/48h: 103566; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 719 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48849696633 · **Generation:** 3821 · **Legacy run:** 48849696633
**Main quote time:** 2026-12-11T18:46:21.120749+00:00 · **Legacy report time:** 2026-12-11T18:46:59.715858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 40.15 | 104.40 | -0.20% | 1.79x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.10104 | 76.94 | -1.33% | 0.96x | WEAK 43/100 | VERY_HIGH 72/100 | Do nothing |
| 3 | XLM/USD | 0.122511 | 73.86 | +0.10% | 0.40x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | GRASS/USD | 0.3263 | 71.28 | -0.52% | 0.99x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | APE/USD | 0.05392 | 71.08 | -0.87% | 6.36x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 6 | XDG/USD | 0.0472035 | 70.63 | +0.09% | 3.44x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | SENT/USD | 0.025916 | 66.07 | -0.82% | 0.74x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 8 | SUI/USD | 0.5806 | 64.67 | -0.22% | 0.97x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | FIGHT/USD | 0.03373 | 58.36 | +0.45% | 0.27x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 10 | UNI/USD | 3.747 | 50.74 | -0.23% | 6.42x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 11 | XDC/USD | 0.024 | 50.40 | -0.29% | 4.67x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 12 | AUD/USD | 0.65211 | 49.34 | +0.06% | 1.77x | MODERATE 60/100 | HIGH 55/100 | Watch |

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
