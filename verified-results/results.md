# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T21:35:30.794277+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48879719112
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4fa8ffddc54b1752068fdd448e9a33f1c0dffb01 (atomic ledger/results publication)
**Ledger generation:** 3834 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.75 | 94.774 | 97.417 | +7.55% | +0.31% | 0.58x | 5.2 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3295 | 85.672 | 73.388 | +8.42% | -0.54% | 2.91x | 21.2 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09958 | 80.542 | 72.871 | +3.13% | -1.47% | 12.49x | 8.0 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | XLM/USD | 0.122319 | 79.930 | 81.727 | +4.29% | -0.83% | 1.24x | 3.7 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025752 | 70.486 | 74.518 | +10.95% | -0.10% | 0.65x | 3.1 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | BCH/USD | 189.7 | 59.271 | 64.431 | +4.39% | -0.24% | 0.60x | 6.8 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5407 | 58.785 | 43.877 | +1.43% | -0.02% | 2.63x | 1.8 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XAUT/USD | 3705 | 57.155 | 41.926 | +1.31% | +0.05% | 3.35x | 0.3 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SUI/USD | 0.577 | 57.115 | 61.614 | +1.19% | -0.07% | 0.58x | 3.5 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.7631 | 54.462 | 40.499 | +0.90% | -0.21% | 13.70x | 3.5 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0471128 | 54.346 | 53.069 | +0.46% | -0.05% | 1.15x | 0.7 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04675 | 49.578 | 35.432 | +0.30% | -0.17% | 9.21x | 2.1 | 2026-12-11T21:35:22.242895+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.417 | 38.75 | +0.31% | 0.58x |
| 2 | XLM/USD | 81.727 | 0.122319 | -0.83% | 1.24x |
| 3 | SENT/USD | 74.518 | 0.025752 | -0.10% | 0.65x |
| 4 | GRASS/USD | 73.388 | 0.3295 | -0.54% | 2.91x |
| 5 | ALGO/USD | 72.871 | 0.09958 | -1.47% | 12.49x |
| 6 | BCH/USD | 64.431 | 189.7 | -0.24% | 0.60x |
| 7 | SUI/USD | 61.614 | 0.577 | -0.07% | 0.58x |
| 8 | XDG/USD | 53.069 | 0.0471128 | -0.05% | 1.15x |
| 9 | DOT/USD | 43.877 | 0.5407 | -0.02% | 2.63x |
| 10 | XAUT/USD | 41.926 | 3705 | +0.05% | 3.35x |
| 11 | UNI/USD | 40.499 | 3.7631 | -0.21% | 13.70x |
| 12 | HBAR/USD | 35.432 | 0.04675 | -0.17% | 9.21x |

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

- Persisted scans: 3834; predictions: 36259; observations: 2320526.
- Matured sampled outcomes across 1/6/24/48h: 104215; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 742 (sampled only; not a success-rate estimate).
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

**Writer:** 48879719112 · **Generation:** 3834 · **Legacy run:** 48879719112
**Main quote time:** 2026-12-11T21:35:30.794277+00:00 · **Legacy report time:** 2026-12-11T21:36:06.223758+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.75 | 94.77 | +0.31% | 0.58x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | GRASS/USD | 0.3295 | 85.67 | -0.54% | 2.91x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.09958 | 80.54 | -1.47% | 12.49x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 4 | XLM/USD | 0.122319 | 79.93 | -0.83% | 1.24x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 5 | SENT/USD | 0.025752 | 70.49 | -0.10% | 0.65x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 6 | BCH/USD | 189.7 | 59.27 | -0.24% | 0.60x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | DOT/USD | 0.5407 | 58.78 | -0.02% | 2.63x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | XAUT/USD | 3705 | 57.16 | +0.05% | 3.35x | STRONG 74/100 | HIGH 60/100 | Watch |
| 9 | SUI/USD | 0.577 | 57.12 | -0.07% | 0.58x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | UNI/USD | 3.7631 | 54.46 | -0.21% | 13.70x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 11 | XDG/USD | 0.0471128 | 54.35 | -0.05% | 1.15x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | HBAR/USD | 0.04675 | 49.58 | -0.17% | 9.21x | MODERATE 55/100 | HIGH 66/100 | Watch |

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
