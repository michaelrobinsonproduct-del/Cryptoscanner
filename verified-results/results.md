# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T02:34:17.338685+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49701980231
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5be89cc90fad0fa681ba0a08cbaa432b1aac6506 (atomic ledger/results publication)
**Ledger generation:** 4325 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 41.81 | 79.856 | 73.293 | +2.95% | +0.90% | 1.21x | 4.8 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 620.89 | 68.210 | 58.527 | +0.63% | -0.53% | 2.23x | 1.8 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | INJ/USD | 4.756 | 62.570 | 46.941 | +1.71% | +0.13% | 13.28x | 4.2 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 6.96166 | 62.223 | 55.940 | +0.56% | -0.07% | 1.66x | 3.0 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 145.5006 | 59.616 | 56.786 | +0.76% | +0.05% | 1.26x | 7.0 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 44438.7 | 59.200 | 58.153 | +0.45% | -0.09% | 1.15x | 0.0 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 55.04 | 58.737 | 56.901 | +0.40% | -0.09% | 1.23x | 1.8 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZRX/USD | 0.0669 | 57.142 | 61.314 | +7.35% | +0.19% | 0.49x | 29.8 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | XMR/USD | 353.09 | 54.228 | 58.038 | +1.08% | +0.78% | 0.23x | 9.1 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5321 | 52.499 | 57.764 | +0.53% | -0.30% | 0.62x | 1.9 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | VVV/USD | 23.1 | 51.672 | 44.761 | +0.36% | -0.22% | 1.80x | 7.8 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XLM/USD | 0.117014 | 50.624 | 50.843 | +0.35% | -0.05% | 1.00x | 2.1 | 2026-12-16T02:34:10.740810+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 73.293 | 41.81 | +0.90% | 1.21x |
| 2 | ZRX/USD | 61.314 | 0.0669 | +0.19% | 0.49x |
| 3 | ZEC/USD | 58.527 | 620.89 | -0.53% | 2.23x |
| 4 | XBT/USD | 58.153 | 44438.7 | -0.09% | 1.15x |
| 5 | XMR/USD | 58.038 | 353.09 | +0.78% | 0.23x |
| 6 | SUI/USD | 57.764 | 0.5321 | -0.30% | 0.62x |
| 7 | SOL/USD | 56.901 | 55.04 | -0.09% | 1.23x |
| 8 | TAO/USD | 56.786 | 145.5006 | +0.05% | 1.26x |
| 9 | LINK/USD | 55.940 | 6.96166 | -0.07% | 1.66x |
| 10 | XLM/USD | 50.843 | 0.117014 | -0.05% | 1.00x |
| 11 | INJ/USD | 46.941 | 4.756 | +0.13% | 13.28x |
| 12 | VVV/USD | 44.761 | 23.1 | -0.22% | 1.80x |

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

- Persisted scans: 4325; predictions: 41794; observations: 2615127.
- Matured sampled outcomes across 1/6/24/48h: 123299; gap abstentions: 38865. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49701980231 · **Generation:** 4325 · **Legacy run:** 49701980231
**Main quote time:** 2026-12-16T02:34:17.338685+00:00 · **Legacy report time:** 2026-12-16T02:34:51.343243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.81 | 79.86 | +0.90% | 1.21x | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 620.89 | 68.21 | -0.53% | 2.23x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD ⭐ | 4.756 | 62.57 | +0.13% | 13.28x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 6.96166 | 62.22 | -0.07% | 1.66x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 145.5006 | 59.62 | +0.05% | 1.26x | MODERATE 55/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 44438.7 | 59.20 | -0.09% | 1.15x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 55.04 | 58.74 | -0.09% | 1.23x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | ZRX/USD | 0.0669 | 57.14 | +0.19% | 0.49x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 9 | XMR/USD | 353.09 | 54.23 | +0.78% | 0.23x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.5321 | 52.50 | -0.30% | 0.62x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | VVV/USD | 23.1 | 51.67 | -0.22% | 1.80x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | XLM/USD | 0.117014 | 50.62 | -0.05% | 1.00x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.75 | 74.84 | +0.90% | 1.21x | 18289 | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | PONS/USD | 0.1419 | 70.54 | +0.50% | 2.52x | 4492 | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 3 | INJ/USD ⭐ | 4.756 | 65.95 | +0.13% | 13.28x | 4321 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | HBAR/USD | 0.04549 | 60.24 | +0.11% | 2.57x | 5371 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
