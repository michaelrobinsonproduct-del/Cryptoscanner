# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T09:24:21.731983+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48269560215
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6e5e2249997f05fe56343514da9178e576beaac7 (atomic ledger/results publication)
**Ledger generation:** 3526 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SYRUP/USD | 0.08045 | 81.600 | 71.098 | +7.30% | -0.90% | 4.85x | 11.2 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79758 | 76.856 | 62.175 | +1.15% | -0.06% | 5.71x | 1.8 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ICNT/USD | 0.3048 | 74.727 | 60.728 | +9.05% | +3.81% | 0.50x | 32.9 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 97/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 60.56 | 71.551 | 68.807 | +2.09% | -0.38% | 1.46x | 1.7 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48255.6 | 68.817 | 69.225 | +2.03% | -0.26% | 1.09x | 0.0 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | APE/USD | 0.04308 | 64.365 | 64.754 | +6.98% | +0.35% | 0.79x | 25.5 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | SOL/USD | 60.25 | 61.413 | 60.026 | +0.96% | -0.36% | 1.32x | 3.3 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ANTS/USD | 0.3292 | 60.119 | 76.462 | +9.22% | -1.86% | 0.30x | 6.1 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | WEAK 35/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.128107 | 53.119 | 48.731 | +0.46% | -0.24% | 1.56x | 6.4 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | VVV/USD | 23.1 | 51.270 | 38.079 | +0.45% | -0.36% | 2.72x | 9.1 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XMR/USD | 349.33 | 51.007 | 57.468 | +0.72% | +0.17% | 0.27x | 5.2 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1438.29 | 50.937 | 59.822 | +0.69% | -0.29% | 0.26x | 0.1 | 2026-12-09T09:24:14.323139+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 76.462 | 0.3292 | -1.86% | 0.30x |
| 2 | SYRUP/USD | 71.098 | 0.08045 | -0.90% | 4.85x |
| 3 | XBT/USD | 69.225 | 48255.6 | -0.26% | 1.09x |
| 4 | HYPE/USD | 68.807 | 60.56 | -0.38% | 1.46x |
| 5 | APE/USD | 64.754 | 0.04308 | +0.35% | 0.79x |
| 6 | XRP/USD | 62.175 | 0.79758 | -0.06% | 5.71x |
| 7 | ICNT/USD | 60.728 | 0.3048 | +3.81% | 0.50x |
| 8 | SOL/USD | 60.026 | 60.25 | -0.36% | 1.32x |
| 9 | ETH/USD | 59.822 | 1438.29 | -0.29% | 0.26x |
| 10 | XMR/USD | 57.468 | 349.33 | +0.17% | 0.27x |
| 11 | ADA/USD | 48.731 | 0.128107 | -0.24% | 1.56x |
| 12 | VVV/USD | 38.079 | 23.1 | -0.36% | 2.72x |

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

- Persisted scans: 3526; predictions: 33040; observations: 2137177.
- Matured sampled outcomes across 1/6/24/48h: 93197; gap abstentions: 35773. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48269560215 · **Generation:** 3526 · **Legacy run:** 48269560215
**Main quote time:** 2026-12-09T09:24:21.731983+00:00 · **Legacy report time:** 2026-12-09T09:24:58.767939+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD | 0.08045 | 81.60 | -0.90% | 4.85x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 2 | XRP/USD | 0.79758 | 76.86 | -0.06% | 5.71x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | ICNT/USD | 0.3048 | 74.73 | +3.81% | 0.50x | MODERATE 57/100 | EXTREME 97/100 | Do nothing |
| 4 | HYPE/USD | 60.56 | 71.55 | -0.38% | 1.46x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48255.6 | 68.82 | -0.26% | 1.09x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | APE/USD | 0.04308 | 64.36 | +0.35% | 0.79x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 7 | SOL/USD | 60.25 | 61.41 | -0.36% | 1.32x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | ANTS/USD | 0.3292 | 60.12 | -1.86% | 0.30x | WEAK 35/100 | EXTREME 85/100 | Do nothing |
| 9 | ADA/USD | 0.128107 | 53.12 | -0.24% | 1.56x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | VVV/USD | 23.1 | 51.27 | -0.36% | 2.72x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | XMR/USD | 349.33 | 51.01 | +0.17% | 0.27x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1438.29 | 50.94 | -0.29% | 0.26x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.085149 | 64.41 | +0.23% | 3.07x | 3098 | STRONG 87/100 | HIGH 67/100 | Watch |
| 2 | ONDO/USD | 0.23057 | 60.50 | +0.18% | 1.47x | 4662 | MODERATE 65/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
