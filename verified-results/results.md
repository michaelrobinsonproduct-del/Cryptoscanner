# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T07:38:50.523027+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52704104609
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0b78e2264bf3d7f5fe3f41799150f322db85bbc5 (atomic ledger/results publication)
**Ledger generation:** 5913 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11966 | 105.529 | 87.059 | +5.30% | +2.95% | 1.37x | 10.0 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003656 | 103.807 | 90.007 | +11.57% | +0.30% | 2.23x | 8.2 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 950.69 | 98.467 | 96.998 | +9.93% | +0.12% | 1.09x | 6.0 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04435 | 91.977 | 89.526 | +8.67% | +0.59% | 0.95x | 11.3 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 5 | STRK/USD | 0.06506 | 90.968 | 88.263 | +10.87% | +1.31% | 0.62x | 12.4 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.09705 | 86.685 | 95.658 | +8.34% | -0.22% | 0.21x | 8.2 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DASH/USD | 32.152 | 86.040 | 75.311 | +10.10% | +1.65% | 1.25x | 18.7 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.34 | 67.289 | 69.301 | +2.65% | +0.21% | 0.69x | 8.6 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1572.89 | 65.511 | 71.024 | +2.39% | -0.06% | 0.48x | 1.4 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2481 | 63.994 | 64.008 | +4.99% | +0.33% | 0.84x | 4.0 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XBT/USD | 48575 | 58.023 | 63.036 | +1.15% | -0.19% | 0.59x | 0.0 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.7555 | 57.700 | 60.425 | +0.78% | -0.14% | 0.80x | 0.1 | 2026-12-30T07:38:42.428158+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.998 | 950.69 | +0.12% | 1.09x |
| 2 | CC/USD | 95.658 | 0.09705 | -0.22% | 0.21x |
| 3 | PENGU/USD | 90.007 | 0.003656 | +0.30% | 2.23x |
| 4 | NIGHT/USD | 89.526 | 0.04435 | +0.59% | 0.95x |
| 5 | STRK/USD | 88.263 | 0.06506 | +1.31% | 0.62x |
| 6 | ALGO/USD | 87.059 | 0.11966 | +2.95% | 1.37x |
| 7 | DASH/USD | 75.311 | 32.152 | +1.65% | 1.25x |
| 8 | ETH/USD | 71.024 | 1572.89 | -0.06% | 0.48x |
| 9 | NEAR/USD | 69.301 | 2.34 | +0.21% | 0.69x |
| 10 | TIA/USD | 64.008 | 0.2481 | +0.33% | 0.84x |
| 11 | XBT/USD | 63.036 | 48575 | -0.19% | 0.59x |
| 12 | XRP/USD | 60.425 | 0.7555 | -0.14% | 0.80x |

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

- Persisted scans: 5913; predictions: 56986; observations: 3570930.
- Matured sampled outcomes across 1/6/24/48h: 173665; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1165 (sampled only; not a success-rate estimate).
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

**Writer:** 52704104609 · **Generation:** 5913 · **Legacy run:** 52704104609
**Main quote time:** 2026-12-30T07:38:50.523027+00:00 · **Legacy report time:** 2026-12-30T07:39:22.994538+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11966 | 105.53 | +2.95% | 1.37x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003656 | 103.81 | +0.30% | 2.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 950.69 | 98.47 | +0.12% | 1.09x | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD | 0.04435 | 91.98 | +0.59% | 0.95x | STRONG 71/100 | HIGH 68/100 | Watch |
| 5 | STRK/USD | 0.06506 | 90.97 | +1.31% | 0.62x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.09705 | 86.68 | -0.22% | 0.21x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 7 | DASH/USD ⭐ | 32.152 | 86.04 | +1.65% | 1.25x | STRONG 83/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.34 | 67.29 | +0.21% | 0.69x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1572.89 | 65.51 | -0.06% | 0.48x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | TIA/USD | 0.2481 | 63.99 | +0.33% | 0.84x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 11 | XBT/USD | 48575 | 58.02 | -0.19% | 0.59x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XRP/USD | 0.7555 | 57.70 | -0.14% | 0.80x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.12 | 100.00 | +2.95% | 1.37x | 12375 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003662 | 87.31 | +0.30% | 2.23x | 10929 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 947.03 | 85.71 | +0.12% | 1.09x | 58548 | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | DASH/USD ⭐ | 32.152 | 81.73 | +1.65% | 1.25x | 2807 | STRONG 81/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ALGO/USD, PENGU/USD, ZEC/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
