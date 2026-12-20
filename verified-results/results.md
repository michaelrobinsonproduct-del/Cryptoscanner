# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T13:51:53.435802+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50632946323
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6fd94f0a87677d6d1d16f91f9c0cd6d76e480be (atomic ledger/results publication)
**Ledger generation:** 4787 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04138 | 106.022 | 80.257 | +6.08% | +2.15% | 3.50x | 2.4 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 31.5 | 96.524 | 97.776 | +10.24% | +1.02% | 0.37x | 4.4 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 698.08 | 92.620 | 68.948 | +2.59% | +1.73% | 4.61x | 8.3 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 43.96 | 73.746 | 54.962 | +0.32% | +0.76% | 3.53x | 4.5 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | EIGEN/USD | 0.0892 | 73.567 | 66.499 | +5.56% | -0.34% | 1.87x | 11.2 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | SOL/USD | 61.21 | 69.452 | 65.219 | +1.58% | -0.23% | 1.54x | 1.6 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1669 | 69.148 | 61.170 | +8.52% | -1.40% | 3.06x | 30.0 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 67 | 68.159 | 58.877 | +0.77% | -0.06% | 1.96x | 3.0 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 8.03085 | 66.268 | 52.201 | +1.63% | -0.19% | 3.30x | 4.6 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 3.8097 | 63.585 | 63.161 | +5.96% | +1.44% | 0.32x | 24.7 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | QNT/USD | 126.12 | 59.250 | 44.751 | +1.29% | +0.71% | 2.09x | 4.0 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79558 | 57.199 | 57.223 | +0.33% | -0.38% | 1.19x | 0.1 | 2026-12-20T13:51:45.685062+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.776 | 31.5 | +1.02% | 0.37x |
| 2 | NIGHT/USD | 80.257 | 0.04138 | +2.15% | 3.50x |
| 3 | ZEC/USD | 68.948 | 698.08 | +1.73% | 4.61x |
| 4 | EIGEN/USD | 66.499 | 0.0892 | -0.34% | 1.87x |
| 5 | SOL/USD | 65.219 | 61.21 | -0.23% | 1.54x |
| 6 | PIEVERSE/USD | 63.161 | 3.8097 | +1.44% | 0.32x |
| 7 | PONS/USD | 61.170 | 0.1669 | -1.40% | 3.06x |
| 8 | HYPE/USD | 58.877 | 67 | -0.06% | 1.96x |
| 9 | XRP/USD | 57.223 | 0.79558 | -0.38% | 1.19x |
| 10 | LTC/USD | 54.962 | 43.96 | +0.76% | 3.53x |
| 11 | LINK/USD | 52.201 | 8.03085 | -0.19% | 3.30x |
| 12 | QNT/USD | 44.751 | 126.12 | +0.71% | 2.09x |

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

- Persisted scans: 4787; predictions: 47087; observations: 2892507.
- Matured sampled outcomes across 1/6/24/48h: 139016; gap abstentions: 45755. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50632946323 · **Generation:** 4787 · **Legacy run:** 50632946323
**Main quote time:** 2026-12-20T13:51:53.435802+00:00 · **Legacy report time:** 2026-12-20T13:52:27.866963+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04138 | 106.02 | +2.15% | 3.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 31.5 | 96.52 | +1.02% | 0.37x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD ⭐ | 698.08 | 92.62 | +1.73% | 4.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 43.96 | 73.75 | +0.76% | 3.53x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | EIGEN/USD | 0.0892 | 73.57 | -0.34% | 1.87x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 6 | SOL/USD | 61.21 | 69.45 | -0.23% | 1.54x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | PONS/USD | 0.1669 | 69.15 | -1.40% | 3.06x | MODERATE 55/100 | EXTREME 89/100 | Do nothing |
| 8 | HYPE/USD | 67 | 68.16 | -0.06% | 1.96x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 8.03085 | 66.27 | -0.19% | 3.30x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | PIEVERSE/USD | 3.8097 | 63.59 | +1.44% | 0.32x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 11 | QNT/USD | 126.12 | 59.25 | +0.71% | 2.09x | STRONG 85/100 | HIGH 55/100 | Watch |
| 12 | XRP/USD | 0.79558 | 57.20 | -0.38% | 1.19x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04147 | 90.36 | +2.15% | 3.50x | 13569 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 699.35 | 83.48 | +1.73% | 4.61x | 14653 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | RIVER/USD | 1.2625 | 75.19 | +0.51% | 1.49x | 3391 | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** NIGHT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
