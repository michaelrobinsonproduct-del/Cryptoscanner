# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T21:15:06.589667+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48648149120
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 859ba66959b5441072da386514052a8f7621f861 (atomic ledger/results publication)
**Ledger generation:** 3721 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10216 | 113.465 | 88.756 | +8.60% | +4.16% | 1.39x | 17.6 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3099 | 88.225 | 66.287 | +9.43% | +3.89% | 1.25x | 29.3 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | MODERATE 69/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | CAP/USD | 0.100575 | 77.424 | 79.471 | +7.99% | +0.59% | 0.50x | 12.3 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | LTC/USD | 36.23 | 69.174 | 60.054 | +0.92% | +0.44% | 1.69x | 2.8 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | APE/USD | 0.05143 | 63.953 | 62.225 | +5.74% | -0.39% | 1.37x | 21.4 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | FET/USD | 0.089 | 61.808 | 53.108 | +2.42% | +0.34% | 1.70x | 11.2 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4604 | 43.556 | 37.614 | +1.52% | -0.10% | 1.65x | 11.0 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | STRK/USD | 0.04351 | 36.261 | 42.450 | +1.00% | -0.05% | 0.40x | 13.8 | 2026-12-10T21:15:01.359132+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.756 | 0.10216 | +4.16% | 1.39x |
| 2 | CAP/USD | 79.471 | 0.100575 | +0.59% | 0.50x |
| 3 | GRASS/USD | 66.287 | 0.3099 | +3.89% | 1.25x |
| 4 | APE/USD | 62.225 | 0.05143 | -0.39% | 1.37x |
| 5 | LTC/USD | 60.054 | 36.23 | +0.44% | 1.69x |
| 6 | FET/USD | 53.108 | 0.089 | +0.34% | 1.70x |
| 7 | STRK/USD | 42.450 | 0.04351 | -0.05% | 0.40x |
| 8 | PEARL/USD | 37.614 | 1.4604 | -0.10% | 1.65x |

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

- Persisted scans: 3721; predictions: 35006; observations: 2253108.
- Matured sampled outcomes across 1/6/24/48h: 99040; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48648149120 · **Generation:** 3721 · **Legacy run:** 48648149120
**Main quote time:** 2026-12-10T21:15:06.589667+00:00 · **Legacy report time:** 2026-12-10T21:15:56.397328+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10216 | 113.46 | +4.16% | 1.39x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3099 | 88.23 | +3.89% | 1.25x | STRONG 79/100 | EXTREME 89/100 | Do nothing |
| 3 | CAP/USD | 0.100575 | 77.42 | +0.59% | 0.50x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 4 | LTC/USD ⭐ | 36.23 | 69.17 | +0.44% | 1.69x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | APE/USD | 0.05143 | 63.95 | -0.39% | 1.37x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 6 | FET/USD ⭐ | 0.089 | 61.81 | +0.34% | 1.70x | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 7 | PEARL/USD | 1.4604 | 43.56 | -0.10% | 1.65x | WEAK 37/100 | VERY_HIGH 72/100 | Watch |
| 8 | STRK/USD | 0.04351 | 36.26 | -0.05% | 0.40x | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10233 | 93.19 | +4.16% | 1.39x | 10898 | STRONG 97/100 | VERY_HIGH 71/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3081 | 77.46 | +3.89% | 1.25x | 2030 | STRONG 79/100 | VERY_HIGH 83/100 | Watch |
| 3 | LCX/USD | 0.02872 | 72.68 | +0.49% | 1.27x | 1636 | STRONG 71/100 | HIGH 67/100 | Watch |
| 4 | LTC/USD ⭐ | 36.27 | 62.94 | +0.44% | 1.69x | 13802 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | FET/USD ⭐ | 0.089 | 61.89 | +0.34% | 1.70x | 6305 | STRONG 76/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, GRASS/USD, LTC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
