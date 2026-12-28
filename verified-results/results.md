# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T23:21:47.302041+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52407146634
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7cd2ea45e2ff9dc013f6e6216f7c1e588fc739d3 (atomic ledger/results publication)
**Ledger generation:** 5724 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 811.69 | 69.781 | 66.727 | +2.09% | +1.07% | 0.77x | 5.8 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 2 | JTO/USD | 0.16699 | 65.329 | 48.164 | +3.24% | +0.43% | 3.46x | 10.8 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.403 | 63.746 | 66.010 | +5.41% | -0.60% | 1.07x | 8.6 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06769 | 63.703 | 52.480 | +3.17% | +0.87% | 1.69x | 11.8 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003455 | 62.883 | 66.972 | +3.26% | +0.58% | 0.30x | 8.7 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04003 | 57.919 | 53.280 | +2.17% | -0.25% | 1.59x | 10.0 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10591 | 54.432 | 61.310 | +3.62% | -0.55% | 0.58x | 10.4 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7595 | 53.303 | 55.515 | +3.77% | +0.50% | 0.53x | 6.6 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.71713 | 43.315 | 43.139 | +0.59% | +0.11% | 0.96x | 9.1 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.3561 | 40.945 | 39.681 | +0.89% | -0.32% | 1.29x | 5.2 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | WEAK 30/100 | HIGH 66/100 | Do nothing | WATCH |
| 11 | QNT/USD | 117.13 | 33.465 | 36.625 | +0.80% | +0.49% | 0.44x | 12.8 | 2026-12-28T23:21:41.190388+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 66.972 | 0.003455 | +0.58% | 0.30x |
| 2 | ZEC/USD | 66.727 | 811.69 | +1.07% | 0.77x |
| 3 | RIVER/USD | 66.010 | 1.403 | -0.60% | 1.07x |
| 4 | ALGO/USD | 61.310 | 0.10591 | -0.55% | 0.58x |
| 5 | TRUMP/USD | 55.515 | 0.7595 | +0.50% | 0.53x |
| 6 | NIGHT/USD | 53.280 | 0.04003 | -0.25% | 1.59x |
| 7 | FARTCOIN/USD | 52.480 | 0.06769 | +0.87% | 1.69x |
| 8 | JTO/USD | 48.164 | 0.16699 | +0.43% | 3.46x |
| 9 | DGAI/USD | 43.139 | 0.71713 | +0.11% | 0.96x |
| 10 | PEARL/USD | 39.681 | 1.3561 | -0.32% | 1.29x |
| 11 | QNT/USD | 36.625 | 117.13 | +0.49% | 0.44x |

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

- Persisted scans: 5724; predictions: 54860; observations: 3456645.
- Matured sampled outcomes across 1/6/24/48h: 167428; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52407146634 · **Generation:** 5724 · **Legacy run:** 52407146634
**Main quote time:** 2026-12-28T23:21:47.302041+00:00 · **Legacy report time:** 2026-12-28T23:22:12.283378+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 811.69 | 69.78 | +1.07% | 0.77x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 2 | JTO/USD ⭐ | 0.16699 | 65.33 | +0.43% | 3.46x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 3 | RIVER/USD | 1.403 | 63.75 | -0.60% | 1.07x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 4 | FARTCOIN/USD ⭐ | 0.06769 | 63.70 | +0.87% | 1.69x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 5 | PUMP/USD | 0.003455 | 62.88 | +0.58% | 0.30x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD | 0.04003 | 57.92 | -0.25% | 1.59x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | ALGO/USD | 0.10591 | 54.43 | -0.55% | 0.58x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | TRUMP/USD | 0.7595 | 53.30 | +0.50% | 0.53x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 9 | DGAI/USD | 0.71713 | 43.31 | +0.11% | 0.96x | WEAK 42/100 | HIGH 62/100 | Watch |
| 10 | PEARL/USD | 1.3561 | 40.94 | -0.32% | 1.29x | WEAK 30/100 | HIGH 66/100 | Do nothing |
| 11 | QNT/USD | 117.13 | 33.47 | +0.49% | 0.44x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.398 | 87.31 | +0.39% | 1.28x | 13515 | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | FARTCOIN/USD ⭐ | 0.06788 | 69.68 | +0.87% | 1.69x | 2289 | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 3 | JTO/USD ⭐ | 0.16699 | 63.57 | +0.43% | 3.46x | 1785 | STRONG 92/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** JTO/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
