# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T06:29:17.574735+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52694370702
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d1c595fcf956aa6fc9409f004c30866294acddc8 (atomic ledger/results publication)
**Ledger generation:** 5906 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09667 | 99.186 | 94.260 | +7.91% | +0.76% | 1.11x | 9.3 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003576 | 95.076 | 88.679 | +9.12% | -0.03% | 1.65x | 5.6 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 937.14 | 94.924 | 99.947 | +8.36% | -0.22% | 0.61x | 0.1 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06365 | 91.262 | 89.602 | +8.47% | -0.44% | 1.39x | 7.9 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3329 | 83.709 | 69.254 | +2.34% | +0.14% | 2.38x | 4.3 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 48718.2 | 74.063 | 65.123 | +1.45% | -0.01% | 1.90x | 0.0 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04292 | 71.708 | 82.459 | +5.17% | -0.76% | 0.31x | 2.3 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1578.28 | 71.346 | 74.148 | +2.74% | +0.06% | 0.69x | 0.1 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.89 | 67.963 | 65.477 | +1.71% | -0.02% | 1.26x | 3.0 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SAGA/USD | 0.01161 | 65.628 | 67.037 | +8.40% | +0.35% | 0.69x | 17.3 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.649 | 62.262 | 69.392 | +3.01% | -0.07% | 0.32x | 6.2 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 60.24 | 59.648 | 65.266 | +1.59% | +0.02% | 0.43x | 1.7 | 2026-12-30T06:29:11.291514+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.947 | 937.14 | -0.22% | 0.61x |
| 2 | CC/USD | 94.260 | 0.09667 | +0.76% | 1.11x |
| 3 | STRK/USD | 89.602 | 0.06365 | -0.44% | 1.39x |
| 4 | PENGU/USD | 88.679 | 0.003576 | -0.03% | 1.65x |
| 5 | NIGHT/USD | 82.459 | 0.04292 | -0.76% | 0.31x |
| 6 | ETH/USD | 74.148 | 1578.28 | +0.06% | 0.69x |
| 7 | UNI/USD | 69.392 | 4.649 | -0.07% | 0.32x |
| 8 | NEAR/USD | 69.254 | 2.3329 | +0.14% | 2.38x |
| 9 | SAGA/USD | 67.037 | 0.01161 | +0.35% | 0.69x |
| 10 | HYPE/USD | 65.477 | 65.89 | -0.02% | 1.26x |
| 11 | SOL/USD | 65.266 | 60.24 | +0.02% | 0.43x |
| 12 | XBT/USD | 65.123 | 48718.2 | -0.01% | 1.90x |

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

- Persisted scans: 5906; predictions: 56902; observations: 3566700.
- Matured sampled outcomes across 1/6/24/48h: 173430; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52694370702 · **Generation:** 5906 · **Legacy run:** 52694370702
**Main quote time:** 2026-12-30T06:29:17.574735+00:00 · **Legacy report time:** 2026-12-30T06:29:56.215068+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09667 | 99.19 | +0.76% | 1.11x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD | 0.003576 | 95.08 | -0.03% | 1.65x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 937.14 | 94.92 | -0.22% | 0.61x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | STRK/USD | 0.06365 | 91.26 | -0.44% | 1.39x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.3329 | 83.71 | +0.14% | 2.38x | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 48718.2 | 74.06 | -0.01% | 1.90x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.04292 | 71.71 | -0.76% | 0.31x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1578.28 | 71.35 | +0.06% | 0.69x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 65.89 | 67.96 | -0.02% | 1.26x | WEAK 44/100 | HIGH 61/100 | Watch |
| 10 | SAGA/USD | 0.01161 | 65.63 | +0.35% | 0.69x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 11 | UNI/USD | 4.649 | 62.26 | -0.07% | 0.32x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 60.24 | 59.65 | +0.02% | 0.43x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09662 | 95.86 | +0.76% | 1.11x | 17805 | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD | 0.122 | 83.25 | +0.41% | 7.53x | 3286 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.3323 | 70.71 | +0.14% | 2.38x | 17341 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
