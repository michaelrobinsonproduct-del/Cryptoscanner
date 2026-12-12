# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T18:05:06.103847+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49007121755
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 13298f854ebd25b1f688f563ee71ae4f7029ecad (atomic ledger/results publication)
**Ledger generation:** 3925 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.83497 | 78.996 | 77.991 | +8.72% | +0.11% | 1.05x | 23.5 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ZEC/USD | 726.54 | 77.887 | 63.272 | +1.34% | -0.08% | 2.86x | 2.2 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 39.91 | 77.333 | 75.126 | +3.23% | +0.28% | 1.08x | 5.0 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SENT/USD | 0.02676 | 70.012 | 50.030 | +3.58% | +1.00% | 6.38x | 11.6 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | FLR/USD | 0.004286 | 65.525 | 68.332 | +6.80% | -0.42% | 0.93x | 16.4 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | SUI/USD | 0.5835 | 63.320 | 48.577 | +1.09% | -0.05% | 2.56x | 3.4 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 47853.8 | 62.130 | 68.728 | +1.96% | -0.07% | 0.38x | 0.0 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 57.71 | 61.298 | 59.266 | +0.73% | -0.10% | 1.26x | 1.7 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZBCN/USD | 0.001424 | 60.928 | 65.135 | +7.80% | +0.28% | 0.44x | 21.1 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.744 | 59.663 | 45.792 | +1.13% | -0.23% | 2.80x | 3.5 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 1.961 | 58.157 | 56.883 | +4.42% | -0.30% | 1.28x | 10.2 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.78294 | 56.155 | 62.620 | +1.14% | -0.17% | 0.44x | 0.8 | 2026-12-12T18:04:59.922492+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 77.991 | 0.83497 | +0.11% | 1.05x |
| 2 | LTC/USD | 75.126 | 39.91 | +0.28% | 1.08x |
| 3 | XBT/USD | 68.728 | 47853.8 | -0.07% | 0.38x |
| 4 | FLR/USD | 68.332 | 0.004286 | -0.42% | 0.93x |
| 5 | ZBCN/USD | 65.135 | 0.001424 | +0.28% | 0.44x |
| 6 | ZEC/USD | 63.272 | 726.54 | -0.08% | 2.86x |
| 7 | XRP/USD | 62.620 | 0.78294 | -0.17% | 0.44x |
| 8 | SOL/USD | 59.266 | 57.71 | -0.10% | 1.26x |
| 9 | LIGHTER/USD | 56.883 | 1.961 | -0.30% | 1.28x |
| 10 | SENT/USD | 50.030 | 0.02676 | +1.00% | 6.38x |
| 11 | SUI/USD | 48.577 | 0.5835 | -0.05% | 2.56x |
| 12 | AVAX/USD | 45.792 | 5.744 | -0.23% | 2.80x |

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

- Persisted scans: 3925; predictions: 37337; observations: 2375210.
- Matured sampled outcomes across 1/6/24/48h: 108413; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 848 (sampled only; not a success-rate estimate).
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

**Writer:** 49007121755 · **Generation:** 3925 · **Legacy run:** 49007121755
**Main quote time:** 2026-12-12T18:05:06.103847+00:00 · **Legacy report time:** 2026-12-12T18:05:38.886305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.83497 | 79.00 | +0.11% | 1.05x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD | 726.54 | 77.89 | -0.08% | 2.86x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD ⭐ | 39.91 | 77.33 | +0.28% | 1.08x | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | SENT/USD ⭐ | 0.02676 | 70.01 | +1.00% | 6.38x | STRONG 95/100 | VERY_HIGH 73/100 | Watch |
| 5 | FLR/USD | 0.004286 | 65.52 | -0.42% | 0.93x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 6 | SUI/USD | 0.5835 | 63.32 | -0.05% | 2.56x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 47853.8 | 62.13 | -0.07% | 0.38x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 57.71 | 61.30 | -0.10% | 1.26x | WEAK 41/100 | HIGH 61/100 | Watch |
| 9 | ZBCN/USD | 0.001424 | 60.93 | +0.28% | 0.44x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 10 | AVAX/USD | 5.744 | 59.66 | -0.23% | 2.80x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | LIGHTER/USD | 1.961 | 58.16 | -0.30% | 1.28x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | XRP/USD | 0.78294 | 56.16 | -0.17% | 0.44x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.9 | 81.63 | +0.28% | 1.08x | 19266 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.8345 | 79.35 | +0.11% | 1.05x | 37131 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 3 | SENT/USD ⭐ | 0.02681 | 78.76 | +1.00% | 6.38x | 4079 | STRONG 99/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DGAI/USD, LTC/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
