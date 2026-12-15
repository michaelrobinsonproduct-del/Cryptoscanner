# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T11:38:34.104360+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49530636455
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8a381b81891216dc19e9253709d4d0b02c296011 (atomic ledger/results publication)
**Ledger generation:** 4238 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09682 | 98.306 | 88.807 | +6.40% | +0.46% | 1.72x | 10.3 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03662 | 90.421 | 91.722 | +6.42% | +0.83% | 0.46x | 8.2 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1038 | 83.636 | 64.250 | +4.32% | +0.88% | 3.22x | 19.3 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.3204 | 75.115 | 59.760 | +1.08% | +0.75% | 2.16x | 5.6 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.120091 | 64.560 | 58.060 | +2.03% | +0.07% | 1.62x | 5.2 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.75066 | 61.934 | 59.892 | +0.71% | +0.27% | 1.07x | 0.1 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CC/USD | 0.07307 | 59.007 | 66.651 | +4.46% | +0.00% | 0.24x | 4.1 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1387.18 | 57.471 | 56.687 | +0.26% | +0.32% | 0.92x | 0.3 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TAO/USD | 145.681 | 56.213 | 59.709 | +0.93% | +0.07% | 0.62x | 3.6 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.119043 | 55.514 | 44.641 | +0.34% | +0.11% | 2.03x | 4.1 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04604 | 54.141 | 38.161 | +0.63% | +0.20% | 3.37x | 4.3 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SAPIEN/USD | 0.04035 | 50.652 | 63.140 | +5.02% | -1.75% | 0.62x | 7.4 | 2026-12-15T11:38:26.223987+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.722 | 0.03662 | +0.83% | 0.46x |
| 2 | ALGO/USD | 88.807 | 0.09682 | +0.46% | 1.72x |
| 3 | CC/USD | 66.651 | 0.07307 | +0.00% | 0.24x |
| 4 | ENA/USD | 64.250 | 0.1038 | +0.88% | 3.22x |
| 5 | SAPIEN/USD | 63.140 | 0.04035 | -1.75% | 0.62x |
| 6 | XRP/USD | 59.892 | 0.75066 | +0.27% | 1.07x |
| 7 | NEAR/USD | 59.760 | 2.3204 | +0.75% | 2.16x |
| 8 | TAO/USD | 59.709 | 145.681 | +0.07% | 0.62x |
| 9 | ADA/USD | 58.060 | 0.120091 | +0.07% | 1.62x |
| 10 | ETH/USD | 56.687 | 1387.18 | +0.32% | 0.92x |
| 11 | XLM/USD | 44.641 | 0.119043 | +0.11% | 2.03x |
| 12 | HBAR/USD | 38.161 | 0.04604 | +0.20% | 3.37x |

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

- Persisted scans: 4238; predictions: 40768; observations: 2563502.
- Matured sampled outcomes across 1/6/24/48h: 121553; gap abstentions: 37051. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49530636455 · **Generation:** 4238 · **Legacy run:** 49530636455
**Main quote time:** 2026-12-15T11:38:34.104360+00:00 · **Legacy report time:** 2026-12-15T11:38:58.588349+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09682 | 98.31 | +0.46% | 1.72x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03662 | 90.42 | +0.83% | 0.46x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1038 | 83.64 | +0.88% | 3.22x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | NEAR/USD | 2.3204 | 75.11 | +0.75% | 2.16x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.120091 | 64.56 | +0.07% | 1.62x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.75066 | 61.93 | +0.27% | 1.07x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | CC/USD | 0.07307 | 59.01 | +0.00% | 0.24x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1387.18 | 57.47 | +0.32% | 0.92x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 145.681 | 56.21 | +0.07% | 0.62x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.119043 | 55.51 | +0.11% | 2.03x | STRONG 73/100 | HIGH 55/100 | Watch |
| 11 | HBAR/USD | 0.04604 | 54.14 | +0.20% | 3.37x | STRONG 72/100 | HIGH 60/100 | Watch |
| 12 | SAPIEN/USD | 0.04035 | 50.65 | -1.75% | 0.62x | WEAK 30/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09682 | 90.44 | +0.46% | 1.72x | 8476 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1038 | 88.82 | +0.88% | 3.22x | 3961 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | FET/USD | 0.0846 | 66.14 | +0.60% | 1.19x | 2533 | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 4 | ADA/USD ⭐ | 0.120119 | 62.71 | +0.07% | 1.62x | 7357 | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.75066 | 59.99 | +0.27% | 1.07x | 28590 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, ENA/USD, ADA/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
