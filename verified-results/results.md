# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T04:46:43.292650+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46577919228
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** f5198907e2785b085828371c42489673221ce53a (atomic ledger/results publication)
**Ledger generation:** 2540 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.535 | 99.375 | 93.018 | +8.86% | +1.04% | 1.12x | 14.0 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | STRONG 80/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002963 | 91.909 | 83.236 | +5.71% | -0.13% | 1.93x | 13.5 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2991 | 82.138 | 87.405 | +5.15% | +0.41% | 0.27x | 7.3 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ENA/USD | 0.108 | 80.721 | 65.257 | +4.05% | +0.09% | 3.22x | 9.3 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.819e-06 | 79.506 | 84.598 | +6.08% | -0.62% | 0.80x | 5.2 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1695.93 | 73.476 | 66.915 | +1.95% | -0.21% | 1.76x | 3.5 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 69.18 | 66.832 | 66.016 | +1.78% | +0.32% | 0.92x | 2.9 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026413 | 64.918 | 70.585 | +5.72% | -0.39% | 0.63x | 0.4 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XBT/USD | 60360.7 | 64.120 | 64.664 | +1.38% | -0.12% | 1.01x | 0.0 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.788 | 63.397 | 72.671 | +5.67% | -0.54% | 0.34x | 7.6 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6818 | 62.103 | 66.713 | +1.88% | +0.16% | 0.46x | 2.9 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.151072 | 59.543 | 66.996 | +2.65% | +0.06% | 0.23x | 4.4 | 2026-12-01T04:46:35.758688+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.018 | 26.535 | +1.04% | 1.12x |
| 2 | NEAR/USD | 87.405 | 3.2991 | +0.41% | 0.27x |
| 3 | PEPE/USD | 84.598 | 3.819e-06 | -0.62% | 0.80x |
| 4 | PUMP/USD | 83.236 | 0.002963 | -0.13% | 1.93x |
| 5 | TRUMP/USD | 72.671 | 0.788 | -0.54% | 0.34x |
| 6 | SENT/USD | 70.585 | 0.026413 | -0.39% | 0.63x |
| 7 | ADA/USD | 66.996 | 0.151072 | +0.06% | 0.23x |
| 8 | ETH/USD | 66.915 | 1695.93 | -0.21% | 1.76x |
| 9 | SUI/USD | 66.713 | 0.6818 | +0.16% | 0.46x |
| 10 | HYPE/USD | 66.016 | 69.18 | +0.32% | 0.92x |
| 11 | ENA/USD | 65.257 | 0.108 | +0.09% | 3.22x |
| 12 | XBT/USD | 64.664 | 60360.7 | -0.12% | 1.01x |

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

- Persisted scans: 2540; predictions: 22676; observations: 1539345.
- Matured sampled outcomes across 1/6/24/48h: 59699; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46577919228 · **Generation:** 2540 · **Legacy run:** 46577919228
**Main quote time:** 2026-12-01T04:46:43.292650+00:00 · **Legacy report time:** 2026-12-01T04:47:37.673884+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.535 | 99.37 | +1.04% | 1.12x | STRONG 90/100 | HIGH 68/100 | Watch |
| 2 | PUMP/USD | 0.002963 | 91.91 | -0.13% | 1.93x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 3 | NEAR/USD | 3.2991 | 82.14 | +0.41% | 0.27x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | ENA/USD ⭐ | 0.108 | 80.72 | +0.09% | 3.22x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 3.819e-06 | 79.51 | -0.62% | 0.80x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1695.93 | 73.48 | -0.21% | 1.76x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 69.18 | 66.83 | +0.32% | 0.92x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | SENT/USD | 0.026413 | 64.92 | -0.39% | 0.63x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 9 | XBT/USD | 60360.7 | 64.12 | -0.12% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | TRUMP/USD | 0.788 | 63.40 | -0.54% | 0.34x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.6818 | 62.10 | +0.16% | 0.46x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.151072 | 59.54 | +0.06% | 0.23x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.538 | 89.24 | +1.04% | 1.12x | 10603 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD ⭐ | 0.108 | 85.22 | +0.09% | 3.22x | 2845 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | SYRUP/USD | 0.07508 | 75.69 | +0.84% | 1.46x | 3103 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 4 | UNI/USD | 4.9883 | 71.78 | +0.09% | 1.09x | 5119 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
