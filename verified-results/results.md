# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T16:10:11.069261+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52787426415
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 82f8b177d24c30375323419a786e54dc4f58e564 (atomic ledger/results publication)
**Ledger generation:** 5960 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.78 | 95.169 | 91.149 | +5.91% | -0.87% | 1.84x | 8.2 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.343 | 94.870 | 86.337 | +6.55% | +0.56% | 1.57x | 8.5 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09584 | 92.744 | 96.975 | +6.99% | -0.88% | 1.02x | 5.2 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 942.5 | 88.491 | 96.339 | +8.98% | -0.35% | 0.39x | 7.3 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4305 | 87.169 | 96.708 | +6.62% | -0.43% | 0.26x | 6.6 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04228 | 86.749 | 76.667 | +3.60% | -0.98% | 3.37x | 7.1 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003503 | 84.860 | 91.328 | +6.90% | -0.65% | 0.68x | 2.9 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11883 | 80.368 | 84.026 | +4.57% | +0.23% | 0.52x | 5.9 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1248 | 66.472 | 75.804 | +6.85% | -0.32% | 0.23x | 16.0 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1574.11 | 64.070 | 72.247 | +2.47% | -0.12% | 0.24x | 0.1 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02529 | 62.114 | 74.433 | +6.89% | -0.59% | 0.06x | 4.0 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | XBT/USD | 48784.1 | 58.578 | 66.084 | +1.58% | -0.06% | 0.28x | 0.0 | 2026-12-30T16:10:05.529754+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.975 | 0.09584 | -0.88% | 1.02x |
| 2 | NEAR/USD | 96.708 | 2.4305 | -0.43% | 0.26x |
| 3 | ZEC/USD | 96.339 | 942.5 | -0.35% | 0.39x |
| 4 | PENGU/USD | 91.328 | 0.003503 | -0.65% | 0.68x |
| 5 | UNI/USD | 91.149 | 4.78 | -0.87% | 1.84x |
| 6 | LIGHTER/USD | 86.337 | 2.343 | +0.56% | 1.57x |
| 7 | ALGO/USD | 84.026 | 0.11883 | +0.23% | 0.52x |
| 8 | NIGHT/USD | 76.667 | 0.04228 | -0.98% | 3.37x |
| 9 | ENA/USD | 75.804 | 0.1248 | -0.32% | 0.23x |
| 10 | XPL/USD | 74.433 | 0.02529 | -0.59% | 0.06x |
| 11 | ETH/USD | 72.247 | 1574.11 | -0.12% | 0.24x |
| 12 | XBT/USD | 66.084 | 48784.1 | -0.06% | 0.28x |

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

- Persisted scans: 5960; predictions: 57550; observations: 3599329.
- Matured sampled outcomes across 1/6/24/48h: 175549; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52787426415 · **Generation:** 5960 · **Legacy run:** 52787426415
**Main quote time:** 2026-12-30T16:10:11.069261+00:00 · **Legacy report time:** 2026-12-30T16:10:46.016255+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.78 | 95.17 | -0.87% | 1.84x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.343 | 94.87 | +0.56% | 1.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.09584 | 92.74 | -0.88% | 1.02x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 942.5 | 88.49 | -0.35% | 0.39x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.4305 | 87.17 | -0.43% | 0.26x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | NIGHT/USD | 0.04228 | 86.75 | -0.98% | 3.37x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | PENGU/USD | 0.003503 | 84.86 | -0.65% | 0.68x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | ALGO/USD | 0.11883 | 80.37 | +0.23% | 0.52x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | ENA/USD | 0.1248 | 66.47 | -0.32% | 0.23x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | ETH/USD | 1574.11 | 64.07 | -0.12% | 0.24x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | XPL/USD | 0.02529 | 62.11 | -0.59% | 0.06x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 12 | XBT/USD | 48784.1 | 58.58 | -0.06% | 0.28x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.328 | 83.28 | +0.56% | 1.57x | 7706 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
