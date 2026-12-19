# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T12:46:37.535337+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50488455459
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6703bb1eef39135f94585a167ad19896d6be04ea (atomic ledger/results publication)
**Ledger generation:** 4681 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 180.4715 | 102.037 | 96.826 | +9.89% | +0.59% | 1.23x | 6.3 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SUI/USD | 0.6156 | 100.041 | 83.819 | +4.23% | +0.44% | 2.40x | 1.6 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03897 | 97.578 | 93.296 | +8.61% | +0.36% | 1.25x | 2.6 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.158e-06 | 95.863 | 84.642 | +5.03% | -0.50% | 2.37x | 7.2 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0498644 | 92.293 | 77.076 | +4.12% | +0.04% | 4.73x | 0.9 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.795 | 91.575 | 77.429 | +3.24% | -0.17% | 5.38x | 0.5 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STRK/USD | 0.04751 | 85.275 | 79.215 | +7.37% | +2.28% | 0.47x | 12.7 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2573 | 84.600 | 80.069 | +9.68% | -0.31% | 1.61x | 11.7 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SOL/USD | 60.23 | 83.208 | 84.990 | +4.40% | -0.22% | 0.93x | 1.7 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XMR/USD | 367.7 | 77.897 | 73.891 | +2.72% | -0.60% | 1.70x | 0.3 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 47147.5 | 76.449 | 77.160 | +3.17% | +0.05% | 0.90x | 0.0 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LTC/USD | 43.2 | 71.927 | 76.476 | +3.40% | +0.19% | 0.45x | 4.6 | 2026-12-19T12:46:29.690303+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.826 | 180.4715 | +0.59% | 1.23x |
| 2 | NIGHT/USD | 93.296 | 0.03897 | +0.36% | 1.25x |
| 3 | SOL/USD | 84.990 | 60.23 | -0.22% | 0.93x |
| 4 | PEPE/USD | 84.642 | 4.158e-06 | -0.50% | 2.37x |
| 5 | SUI/USD | 83.819 | 0.6156 | +0.44% | 2.40x |
| 6 | WLD/USD | 80.069 | 0.2573 | -0.31% | 1.61x |
| 7 | STRK/USD | 79.215 | 0.04751 | +2.28% | 0.47x |
| 8 | XRP/USD | 77.429 | 0.795 | -0.17% | 5.38x |
| 9 | XBT/USD | 77.160 | 47147.5 | +0.05% | 0.90x |
| 10 | XDG/USD | 77.076 | 0.0498644 | +0.04% | 4.73x |
| 11 | LTC/USD | 76.476 | 43.2 | +0.19% | 0.45x |
| 12 | XMR/USD | 73.891 | 367.7 | -0.60% | 1.70x |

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

- Persisted scans: 4681; predictions: 46036; observations: 2828694.
- Matured sampled outcomes across 1/6/24/48h: 136042; gap abstentions: 44215. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50488455459 · **Generation:** 4681 · **Legacy run:** 50488455459
**Main quote time:** 2026-12-19T12:46:37.535337+00:00 · **Legacy report time:** 2026-12-19T12:47:05.884686+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 180.4715 | 102.04 | +0.59% | 1.23x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6156 | 100.04 | +0.44% | 2.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03897 | 97.58 | +0.36% | 1.25x | STRONG 94/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD | 4.158e-06 | 95.86 | -0.50% | 2.37x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0498644 | 92.29 | +0.04% | 4.73x | STRONG 91/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD | 0.795 | 91.57 | -0.17% | 5.38x | STRONG 76/100 | HIGH 61/100 | Watch |
| 7 | STRK/USD | 0.04751 | 85.27 | +2.28% | 0.47x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 8 | WLD/USD | 0.2573 | 84.60 | -0.31% | 1.61x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 9 | SOL/USD | 60.23 | 83.21 | -0.22% | 0.93x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 10 | XMR/USD | 367.7 | 77.90 | -0.60% | 1.70x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 47147.5 | 76.45 | +0.05% | 0.90x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 12 | LTC/USD | 43.2 | 71.93 | +0.19% | 0.45x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.616 | 100.00 | +0.44% | 2.40x | 7470 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03902 | 93.71 | +0.36% | 1.25x | 21812 | STRONG 92/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD ⭐ | 180.6518 | 91.56 | +0.59% | 1.23x | 13586 | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD | 0.134591 | 85.47 | +0.06% | 2.33x | 8845 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | SKY/USD | 0.04839 | 78.58 | +0.06% | 2.18x | 3079 | STRONG 84/100 | HIGH 60/100 | Watch |
| 6 | TRUST/USD | 0.07588 | 75.14 | +0.13% | 1.14x | 5289 | MODERATE 58/100 | HIGH 68/100 | Watch |

**Same-run overlap:** TAO/USD, SUI/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
