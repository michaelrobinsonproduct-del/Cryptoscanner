# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T05:31:21.516496+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49219167409
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 33a7988c08220b805952b56bb0af4be3575d0a44 (atomic ledger/results publication)
**Ledger generation:** 4074 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00712 | 75.540 | 65.528 | +5.33% | -0.56% | 2.28x | 14.1 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09571 | 74.325 | 60.471 | +2.97% | -0.23% | 2.89x | 6.3 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XPL/USD | 0.02699 | 63.846 | 49.587 | +2.66% | -0.15% | 2.68x | 3.7 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ETH/USD | 1473.67 | 62.858 | 57.124 | +0.31% | +0.04% | 1.55x | 0.1 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 57.83 | 62.499 | 59.011 | +0.70% | +0.03% | 1.33x | 1.7 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0481519 | 58.187 | 42.312 | +0.60% | +0.17% | 2.85x | 0.2 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CRV/USD | 0.12716 | 53.803 | 40.410 | +1.30% | -0.32% | 4.76x | 4.7 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003244 | 51.717 | 36.717 | +0.90% | +0.00% | 5.06x | 3.1 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5238 | 48.361 | 57.963 | +0.71% | -0.31% | 0.20x | 4.0 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.12382 | 47.933 | 42.195 | +0.46% | +0.16% | 1.49x | 3.6 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5796 | 36.954 | 39.822 | +0.42% | +0.12% | 0.65x | 1.7 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04814 | 36.751 | 44.355 | +1.97% | -0.04% | 0.26x | 4.2 | 2026-12-14T05:31:14.694280+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 65.528 | 0.00712 | -0.56% | 2.28x |
| 2 | ALGO/USD | 60.471 | 0.09571 | -0.23% | 2.89x |
| 3 | SOL/USD | 59.011 | 57.83 | +0.03% | 1.33x |
| 4 | NEAR/USD | 57.963 | 2.5238 | -0.31% | 0.20x |
| 5 | ETH/USD | 57.124 | 1473.67 | +0.04% | 1.55x |
| 6 | XPL/USD | 49.587 | 0.02699 | -0.15% | 2.68x |
| 7 | HBAR/USD | 44.355 | 0.04814 | -0.04% | 0.26x |
| 8 | XDG/USD | 42.312 | 0.0481519 | +0.17% | 2.85x |
| 9 | XLM/USD | 42.195 | 0.12382 | +0.16% | 1.49x |
| 10 | CRV/USD | 40.410 | 0.12716 | -0.32% | 4.76x |
| 11 | SUI/USD | 39.822 | 0.5796 | +0.12% | 0.65x |
| 12 | PENGU/USD | 36.717 | 0.003244 | +0.00% | 5.06x |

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

- Persisted scans: 4074; predictions: 39086; observations: 2464904.
- Matured sampled outcomes across 1/6/24/48h: 115742; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49219167409 · **Generation:** 4074 · **Legacy run:** 49219167409
**Main quote time:** 2026-12-14T05:31:21.516496+00:00 · **Legacy report time:** 2026-12-14T05:32:17.062488+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00712 | 75.54 | -0.56% | 2.28x | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD | 0.09571 | 74.32 | -0.23% | 2.89x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | XPL/USD | 0.02699 | 63.85 | -0.15% | 2.68x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 4 | ETH/USD | 1473.67 | 62.86 | +0.04% | 1.55x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 57.83 | 62.50 | +0.03% | 1.33x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0481519 | 58.19 | +0.17% | 2.85x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | CRV/USD | 0.12716 | 53.80 | -0.32% | 4.76x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 8 | PENGU/USD | 0.003244 | 51.72 | +0.00% | 5.06x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | NEAR/USD | 2.5238 | 48.36 | -0.31% | 0.20x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.12382 | 47.93 | +0.16% | 1.49x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.5796 | 36.95 | +0.12% | 0.65x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.04814 | 36.75 | -0.04% | 0.26x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
