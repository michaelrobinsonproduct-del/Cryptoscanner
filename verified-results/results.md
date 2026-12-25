# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T02:25:42.895490+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51708385172
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 36abfffa7c5719f3927c72a7af7614558edfc13d (atomic ledger/results publication)
**Ledger generation:** 5334 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BMT/USD | 0.01714 | 77.680 | 58.917 | +7.87% | +2.63% | 1.56x | 35.1 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | XMR/USD | 389.48 | 72.341 | 63.539 | +1.38% | +0.40% | 1.68x | 2.3 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 49449.4 | 72.190 | 58.781 | +0.54% | -0.32% | 3.25x | 0.0 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.95151 | 69.826 | 55.948 | +0.37% | -0.22% | 12.09x | 2.7 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1568.31 | 57.594 | 57.970 | +0.51% | -0.25% | 1.09x | 1.1 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | UNI/USD | 4.4892 | 57.480 | 42.380 | +0.90% | +0.02% | 10.29x | 6.2 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEC/USD | 811.4 | 57.459 | 55.456 | +0.40% | -0.57% | 1.48x | 4.7 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BAT/USD | 0.06649 | 57.378 | 67.834 | +6.16% | -0.40% | 0.16x | 15.0 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | SOL/USD | 61.47 | 56.596 | 57.390 | +0.46% | -0.24% | 1.04x | 1.6 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81573 | 55.813 | 59.263 | +0.65% | -0.17% | 0.74x | 0.6 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.2634 | 53.066 | 59.064 | +0.83% | -0.28% | 0.54x | 3.5 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.03706 | 52.160 | 61.131 | +2.07% | -1.31% | 0.76x | 2.7 | 2026-12-25T02:25:35.291461+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BAT/USD | 67.834 | 0.06649 | -0.40% | 0.16x |
| 2 | XMR/USD | 63.539 | 389.48 | +0.40% | 1.68x |
| 3 | NIGHT/USD | 61.131 | 0.03706 | -1.31% | 0.76x |
| 4 | XRP/USD | 59.263 | 0.81573 | -0.17% | 0.74x |
| 5 | NEAR/USD | 59.064 | 2.2634 | -0.28% | 0.54x |
| 6 | BMT/USD | 58.917 | 0.01714 | +2.63% | 1.56x |
| 7 | XBT/USD | 58.781 | 49449.4 | -0.32% | 3.25x |
| 8 | ETH/USD | 57.970 | 1568.31 | -0.25% | 1.09x |
| 9 | SOL/USD | 57.390 | 61.47 | -0.24% | 1.04x |
| 10 | LINK/USD | 55.948 | 7.95151 | -0.22% | 12.09x |
| 11 | ZEC/USD | 55.456 | 811.4 | -0.57% | 1.48x |
| 12 | UNI/USD | 42.380 | 4.4892 | +0.02% | 10.29x |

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

- Persisted scans: 5334; predictions: 51718; observations: 3221212.
- Matured sampled outcomes across 1/6/24/48h: 153712; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51708385172 · **Generation:** 5334 · **Legacy run:** 51708385172
**Main quote time:** 2026-12-25T02:25:42.895490+00:00 · **Legacy report time:** 2026-12-25T02:26:06.367656+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BMT/USD | 0.01714 | 77.68 | +2.63% | 1.56x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 2 | XMR/USD ⭐ | 389.48 | 72.34 | +0.40% | 1.68x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 49449.4 | 72.19 | -0.32% | 3.25x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.95151 | 69.83 | -0.22% | 12.09x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1568.31 | 57.59 | -0.25% | 1.09x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | UNI/USD | 4.4892 | 57.48 | +0.02% | 10.29x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | ZEC/USD | 811.4 | 57.46 | -0.57% | 1.48x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | BAT/USD | 0.06649 | 57.38 | -0.40% | 0.16x | WEAK 29/100 | EXTREME 87/100 | Do nothing |
| 9 | SOL/USD | 61.47 | 56.60 | -0.24% | 1.04x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.81573 | 55.81 | -0.17% | 0.74x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NEAR/USD | 2.2634 | 53.07 | -0.28% | 0.54x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NIGHT/USD | 0.03706 | 52.16 | -1.31% | 0.76x | WEAK 31/100 | VERY_HIGH 72/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 389.52 | 65.99 | +0.40% | 1.68x | 9593 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | DRV/USD | 0.34587 | 57.45 | +1.40% | 1.20x | 840 | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
