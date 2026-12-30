# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T11:15:03.219217+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52737517848
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 757bd0bf46f99cd975cde7137e22d61ef1e0e175 (atomic ledger/results publication)
**Ledger generation:** 5933 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12199 | 109.466 | 94.671 | +7.35% | -0.04% | 5.93x | 10.7 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | DASH/USD | 31.755 | 106.465 | 83.946 | +8.74% | +1.50% | 5.10x | 11.4 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.4114 | 98.169 | 91.145 | +5.79% | +0.38% | 1.51x | 8.7 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PENGU/USD | 0.00356 | 92.530 | 91.562 | +8.64% | +0.31% | 0.94x | 11.2 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.0444 | 92.097 | 98.875 | +8.80% | -0.04% | 0.34x | 2.2 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ZEC/USD | 941.73 | 90.845 | 97.344 | +8.89% | -0.60% | 0.65x | 5.3 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1252 | 90.660 | 74.863 | +7.19% | +0.16% | 9.92x | 16.0 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.09761 | 86.824 | 94.839 | +8.96% | -0.40% | 0.40x | 7.2 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1577.12 | 77.811 | 73.619 | +2.66% | +0.01% | 1.41x | 0.1 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5591 | 72.718 | 58.877 | +1.95% | -0.23% | 5.91x | 1.8 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.44 | 71.105 | 57.282 | +2.81% | -0.24% | 8.94x | 0.7 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02517 | 69.542 | 67.651 | +6.38% | +0.48% | 0.95x | 15.9 | 2026-12-30T11:14:57.114708+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.875 | 0.0444 | -0.04% | 0.34x |
| 2 | ZEC/USD | 97.344 | 941.73 | -0.60% | 0.65x |
| 3 | CC/USD | 94.839 | 0.09761 | -0.40% | 0.40x |
| 4 | ALGO/USD | 94.671 | 0.12199 | -0.04% | 5.93x |
| 5 | PENGU/USD | 91.562 | 0.00356 | +0.31% | 0.94x |
| 6 | NEAR/USD | 91.145 | 2.4114 | +0.38% | 1.51x |
| 7 | DASH/USD | 83.946 | 31.755 | +1.50% | 5.10x |
| 8 | ENA/USD | 74.863 | 0.1252 | +0.16% | 9.92x |
| 9 | ETH/USD | 73.619 | 1577.12 | +0.01% | 1.41x |
| 10 | XPL/USD | 67.651 | 0.02517 | +0.48% | 0.95x |
| 11 | SUI/USD | 58.877 | 0.5591 | -0.23% | 5.91x |
| 12 | PEARL/USD | 57.282 | 1.44 | -0.24% | 8.94x |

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

- Persisted scans: 5933; predictions: 57226; observations: 3583012.
- Matured sampled outcomes across 1/6/24/48h: 174465; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52737517848 · **Generation:** 5933 · **Legacy run:** 52737517848
**Main quote time:** 2026-12-30T11:15:03.219217+00:00 · **Legacy report time:** 2026-12-30T11:15:52.152028+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.12199 | 109.47 | -0.04% | 5.93x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | DASH/USD ⭐ | 31.755 | 106.46 | +1.50% | 5.10x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD | 2.4114 | 98.17 | +0.38% | 1.51x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | PENGU/USD | 0.00356 | 92.53 | +0.31% | 0.94x | STRONG 71/100 | HIGH 68/100 | Watch |
| 5 | NIGHT/USD | 0.0444 | 92.10 | -0.04% | 0.34x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | ZEC/USD | 941.73 | 90.84 | -0.60% | 0.65x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | ENA/USD | 0.1252 | 90.66 | +0.16% | 9.92x | STRONG 85/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.09761 | 86.82 | -0.40% | 0.40x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1577.12 | 77.81 | +0.01% | 1.41x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.5591 | 72.72 | -0.23% | 5.91x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 11 | PEARL/USD | 1.44 | 71.10 | -0.24% | 8.94x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 12 | XPL/USD | 0.02517 | 69.54 | +0.48% | 0.95x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 31.711 | 87.83 | +0.35% | 5.85x | 4121 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
