# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T12:43:44.646419+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52522481959
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d2ee5453e4bc0ecf306fe8e5958e0006b6242af (atomic ledger/results publication)
**Ledger generation:** 5803 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.461 | 100.269 | 82.022 | +4.75% | +0.65% | 3.26x | 12.5 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PENGU/USD | 0.003534 | 87.493 | 74.046 | +11.45% | +1.88% | 1.40x | 11.4 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2382 | 80.026 | 62.470 | +1.45% | +0.51% | 2.56x | 5.4 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.09539 | 79.540 | 86.808 | +7.79% | +0.06% | 0.24x | 8.4 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00039588 | 61.426 | 63.327 | +6.48% | +1.29% | 0.17x | 27.3 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | LTC/USD | 39.99 | 55.364 | 56.738 | +0.43% | +0.68% | 0.52x | 2.5 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10837 | 46.401 | 53.098 | +1.65% | +0.18% | 0.24x | 5.5 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ANTS/USD | 0.4924 | 43.492 | 54.868 | +8.55% | -1.04% | 0.38x | 42.8 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | WEAK 12/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.02952 | 41.919 | 41.839 | +2.00% | -0.10% | 1.06x | 6.8 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.77e-06 | 40.665 | 36.734 | +0.43% | +0.35% | 1.22x | 5.3 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 11 | TRX/USD | 0.285987 | 38.951 | 42.064 | +0.60% | -0.06% | 0.72x | 0.0 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.72109 | 37.748 | 35.209 | +0.41% | +0.39% | 1.06x | 22.1 | 2026-12-29T12:43:35.700435+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 86.808 | 0.09539 | +0.06% | 0.24x |
| 2 | VVV/USD | 82.022 | 38.461 | +0.65% | 3.26x |
| 3 | PENGU/USD | 74.046 | 0.003534 | +1.88% | 1.40x |
| 4 | AKE/USD | 63.327 | 0.00039588 | +1.29% | 0.17x |
| 5 | NEAR/USD | 62.470 | 2.2382 | +0.51% | 2.56x |
| 6 | LTC/USD | 56.738 | 39.99 | +0.68% | 0.52x |
| 7 | ANTS/USD | 54.868 | 0.4924 | -1.04% | 0.38x |
| 8 | ALGO/USD | 53.098 | 0.10837 | +0.18% | 0.24x |
| 9 | TRX/USD | 42.064 | 0.285987 | -0.06% | 0.72x |
| 10 | ZAMA/USD | 41.839 | 0.02952 | -0.10% | 1.06x |
| 11 | PEPE/USD | 36.734 | 3.77e-06 | +0.35% | 1.22x |
| 12 | DGAI/USD | 35.209 | 0.72109 | +0.39% | 1.06x |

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

- Persisted scans: 5803; predictions: 55720; observations: 3504434.
- Matured sampled outcomes across 1/6/24/48h: 169585; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52522481959 · **Generation:** 5803 · **Legacy run:** 52522481959
**Main quote time:** 2026-12-29T12:43:44.646419+00:00 · **Legacy report time:** 2026-12-29T12:44:26.382802+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.461 | 100.27 | +0.65% | 3.26x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003534 | 87.49 | +1.88% | 1.40x | STRONG 94/100 | HIGH 66/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2382 | 80.03 | +0.51% | 2.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD | 0.09539 | 79.54 | +0.06% | 0.24x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | AKE/USD | 0.00039588 | 61.43 | +1.29% | 0.17x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 6 | LTC/USD | 39.99 | 55.36 | +0.68% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | ALGO/USD | 0.10837 | 46.40 | +0.18% | 0.24x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 8 | ANTS/USD | 0.4924 | 43.49 | -1.04% | 0.38x | WEAK 12/100 | EXTREME 100/100 | Do nothing |
| 9 | ZAMA/USD | 0.02952 | 41.92 | -0.10% | 1.06x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | PEPE/USD | 3.77e-06 | 40.66 | +0.35% | 1.22x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 11 | TRX/USD | 0.285987 | 38.95 | -0.06% | 0.72x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DGAI/USD | 0.72109 | 37.75 | +0.39% | 1.06x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.34 | 94.95 | +0.65% | 3.26x | 17817 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003514 | 80.10 | +1.88% | 1.40x | 3225 | STRONG 95/100 | HIGH 60/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2368 | 69.27 | +0.51% | 2.56x | 12022 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 817.88 | 56.26 | +0.69% | 1.79x | 23737 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, PENGU/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
