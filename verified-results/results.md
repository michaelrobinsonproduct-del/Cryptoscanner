# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T14:55:25.757141+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52773869246
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 26581f12cf0e027b3952379855ebea0249592a89 (atomic ledger/results publication)
**Ledger generation:** 5953 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.47 | 105.563 | 99.798 | +8.36% | +0.96% | 1.10x | 0.4 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003543 | 102.106 | 93.281 | +8.12% | +1.17% | 1.30x | 2.8 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 963.81 | 95.837 | 96.677 | +11.44% | +0.92% | 0.45x | 6.6 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | UNI/USD | 4.799 | 94.601 | 94.511 | +6.33% | +0.72% | 0.65x | 5.8 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.09679 | 90.433 | 91.907 | +8.05% | -0.70% | 1.20x | 15.5 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11978 | 89.526 | 87.813 | +5.40% | +1.42% | 0.46x | 10.0 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04282 | 83.203 | 88.309 | +4.93% | +0.33% | 0.33x | 2.3 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2551 | 80.231 | 77.481 | +6.34% | +1.03% | 0.76x | 7.8 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1586.71 | 78.163 | 77.485 | +3.29% | +0.80% | 0.67x | 1.1 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 49070.5 | 77.120 | 70.258 | +2.18% | +1.11% | 1.13x | 0.0 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 60.51 | 76.557 | 68.457 | +2.04% | +0.77% | 1.43x | 1.7 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1253 | 76.006 | 76.180 | +7.28% | +0.72% | 0.62x | 16.0 | 2026-12-30T14:55:17.479870+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.798 | 2.47 | +0.96% | 1.10x |
| 2 | ZEC/USD | 96.677 | 963.81 | +0.92% | 0.45x |
| 3 | UNI/USD | 94.511 | 4.799 | +0.72% | 0.65x |
| 4 | PENGU/USD | 93.281 | 0.003543 | +1.17% | 1.30x |
| 5 | CC/USD | 91.907 | 0.09679 | -0.70% | 1.20x |
| 6 | NIGHT/USD | 88.309 | 0.04282 | +0.33% | 0.33x |
| 7 | ALGO/USD | 87.813 | 0.11978 | +1.42% | 0.46x |
| 8 | ETH/USD | 77.485 | 1586.71 | +0.80% | 0.67x |
| 9 | WLD/USD | 77.481 | 0.2551 | +1.03% | 0.76x |
| 10 | ENA/USD | 76.180 | 0.1253 | +0.72% | 0.62x |
| 11 | XBT/USD | 70.258 | 49070.5 | +1.11% | 1.13x |
| 12 | SOL/USD | 68.457 | 60.51 | +0.77% | 1.43x |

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

- Persisted scans: 5953; predictions: 57466; observations: 3595098.
- Matured sampled outcomes across 1/6/24/48h: 175247; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52773869246 · **Generation:** 5953 · **Legacy run:** 52773869246
**Main quote time:** 2026-12-30T14:55:25.757141+00:00 · **Legacy report time:** 2026-12-30T14:56:11.900283+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.47 | 105.56 | +0.96% | 1.10x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003543 | 102.11 | +1.17% | 1.30x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 963.81 | 95.84 | +0.92% | 0.45x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | UNI/USD | 4.799 | 94.60 | +0.72% | 0.65x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.09679 | 90.43 | -0.70% | 1.20x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 6 | ALGO/USD | 0.11978 | 89.53 | +1.42% | 0.46x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 7 | NIGHT/USD | 0.04282 | 83.20 | +0.33% | 0.33x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.2551 | 80.23 | +1.03% | 0.76x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1586.71 | 78.16 | +0.80% | 0.67x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD ⭐ | 49070.5 | 77.12 | +1.11% | 1.13x | STRONG 84/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 60.51 | 76.56 | +0.77% | 1.43x | STRONG 83/100 | HIGH 55/100 | Watch |
| 12 | ENA/USD | 0.1253 | 76.01 | +0.72% | 0.62x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4752 | 90.32 | +0.96% | 1.10x | 24971 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003543 | 90.22 | +1.17% | 1.30x | 11024 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | AAVE/USD | 95.43 | 85.67 | +0.99% | 1.47x | 4723 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 49149 | 83.95 | +1.11% | 1.13x | 125720 | STRONG 87/100 | HIGH 62/100 | Watch |
| 5 | DOT/USD | 0.5383 | 82.50 | +0.73% | 1.34x | 8600 | STRONG 86/100 | HIGH 60/100 | Watch |

**Same-run overlap:** NEAR/USD, PENGU/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
