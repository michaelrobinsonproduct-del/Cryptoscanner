# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T18:21:10.160223+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49869251517
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f06f529b7c90ed21bce39251996afa97fb8dfb8a (atomic ledger/results publication)
**Ledger generation:** 4408 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.1994 | 76.963 | 70.192 | +7.09% | -0.55% | 1.95x | 15.1 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | BASED/USD | 0.05254 | 61.614 | 69.484 | +6.29% | -0.30% | 0.36x | 20.9 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | WEAK 26/100 | EXTREME 93/100 | Do nothing | WATCH |
| 3 | PEPE/USD | 3.547e-06 | 60.675 | 61.889 | +2.60% | -0.65% | 1.20x | 2.8 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TAO/USD | 146.9607 | 59.629 | 63.211 | +1.77% | +0.24% | 0.52x | 8.3 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | FIL/USD | 0.3812 | 54.896 | 39.370 | +1.63% | +0.10% | 5.59x | 7.9 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ZBCN/USD | 0.001426 | 51.965 | 46.329 | +2.30% | -1.38% | 2.26x | 7.0 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 7 | ENA/USD | 0.0969 | 49.547 | 42.512 | +0.52% | +0.62% | 1.39x | 10.3 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.5335 | 45.766 | 48.726 | +3.10% | -0.79% | 1.10x | 11.3 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.7716 | 42.396 | 42.777 | +1.79% | -1.00% | 1.46x | 10.4 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02356 | 31.932 | 26.798 | +0.55% | +0.08% | 1.47x | 17.0 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ZRO/USD | 0.613 | 23.681 | 30.349 | +1.66% | +0.00% | 0.33x | 32.5 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | WLFI/USD | 0.00615 | 21.170 | 18.519 | +0.49% | +0.33% | 1.10x | 32.6 | 2026-12-16T18:21:01.807947+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 70.192 | 0.1994 | -0.55% | 1.95x |
| 2 | BASED/USD | 69.484 | 0.05254 | -0.30% | 0.36x |
| 3 | TAO/USD | 63.211 | 146.9607 | +0.24% | 0.52x |
| 4 | PEPE/USD | 61.889 | 3.547e-06 | -0.65% | 1.20x |
| 5 | PIEVERSE/USD | 48.726 | 4.5335 | -0.79% | 1.10x |
| 6 | ZBCN/USD | 46.329 | 0.001426 | -1.38% | 2.26x |
| 7 | TRUMP/USD | 42.777 | 0.7716 | -1.00% | 1.46x |
| 8 | ENA/USD | 42.512 | 0.0969 | +0.62% | 1.39x |
| 9 | FIL/USD | 39.370 | 0.3812 | +0.10% | 5.59x |
| 10 | ZRO/USD | 30.349 | 0.613 | +0.00% | 0.33x |
| 11 | XDC/USD | 26.798 | 0.02356 | +0.08% | 1.47x |
| 12 | WLFI/USD | 18.519 | 0.00615 | +0.33% | 1.10x |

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

- Persisted scans: 4408; predictions: 42781; observations: 2664861.
- Matured sampled outcomes across 1/6/24/48h: 125904; gap abstentions: 40195. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49869251517 · **Generation:** 4408 · **Legacy run:** 49869251517
**Main quote time:** 2026-12-16T18:21:10.160223+00:00 · **Legacy report time:** 2026-12-16T18:21:43.051207+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.1994 | 76.96 | -0.55% | 1.95x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 2 | BASED/USD | 0.05254 | 61.61 | -0.30% | 0.36x | WEAK 26/100 | EXTREME 93/100 | Do nothing |
| 3 | PEPE/USD | 3.547e-06 | 60.67 | -0.65% | 1.20x | WEAK 40/100 | HIGH 68/100 | Watch |
| 4 | TAO/USD | 146.9607 | 59.63 | +0.24% | 0.52x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | FIL/USD ⭐ | 0.3812 | 54.90 | +0.10% | 5.59x | STRONG 82/100 | HIGH 60/100 | Watch |
| 6 | ZBCN/USD | 0.001426 | 51.97 | -1.38% | 2.26x | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing |
| 7 | ENA/USD | 0.0969 | 49.55 | +0.62% | 1.39x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | PIEVERSE/USD | 4.5335 | 45.77 | -0.79% | 1.10x | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | TRUMP/USD | 0.7716 | 42.40 | -1.00% | 1.46x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDC/USD | 0.02356 | 31.93 | +0.08% | 1.47x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 11 | ZRO/USD | 0.613 | 23.68 | +0.00% | 0.33x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 12 | WLFI/USD | 0.00615 | 21.17 | +0.33% | 1.10x | WEAK 36/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIL/USD ⭐ | 0.3831 | 50.55 | +0.10% | 5.59x | 1858 | STRONG 80/100 | HIGH 60/100 | Watch |

**Same-run overlap:** FIL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
