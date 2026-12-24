# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T07:15:36.466319+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51533160815
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 880df3d46af18626deafc6f8842212389577370c (atomic ledger/results publication)
**Ledger generation:** 5249 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47709.7 | 81.980 | 65.490 | +1.50% | +0.30% | 2.65x | 0.0 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03753 | 79.539 | 58.309 | +2.99% | +1.25% | 9.01x | 8.0 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1542.66 | 79.491 | 63.283 | +1.19% | +0.24% | 6.74x | 0.1 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 32.983 | 78.823 | 59.619 | +1.80% | +0.84% | 3.67x | 7.6 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TAO/USD | 170.4249 | 75.071 | 58.906 | +0.98% | +0.23% | 4.64x | 5.9 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XDG/USD | 0.0498931 | 71.643 | 56.652 | +0.31% | -0.00% | 3.76x | 1.1 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78496 | 63.287 | 63.773 | +1.38% | +0.09% | 0.91x | 1.8 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002873 | 62.277 | 55.870 | +2.90% | +1.20% | 1.04x | 10.4 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ZEC/USD | 724.53 | 62.198 | 65.311 | +1.80% | +0.36% | 0.51x | 4.6 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 59.6 | 60.844 | 59.367 | +0.74% | +0.13% | 1.08x | 1.7 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.24 | 59.843 | 65.683 | +1.63% | +0.09% | 0.37x | 1.4 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.2202 | 55.032 | 55.098 | +0.32% | +0.22% | 0.89x | 3.6 | 2026-12-24T07:15:30.224055+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 65.683 | 69.24 | +0.09% | 0.37x |
| 2 | XBT/USD | 65.490 | 47709.7 | +0.30% | 2.65x |
| 3 | ZEC/USD | 65.311 | 724.53 | +0.36% | 0.51x |
| 4 | XRP/USD | 63.773 | 0.78496 | +0.09% | 0.91x |
| 5 | ETH/USD | 63.283 | 1542.66 | +0.24% | 6.74x |
| 6 | VVV/USD | 59.619 | 32.983 | +0.84% | 3.67x |
| 7 | SOL/USD | 59.367 | 59.6 | +0.13% | 1.08x |
| 8 | TAO/USD | 58.906 | 170.4249 | +0.23% | 4.64x |
| 9 | NIGHT/USD | 58.309 | 0.03753 | +1.25% | 9.01x |
| 10 | XDG/USD | 56.652 | 0.0498931 | -0.00% | 3.76x |
| 11 | PUMP/USD | 55.870 | 0.002873 | +1.20% | 1.04x |
| 12 | NEAR/USD | 55.098 | 2.2202 | +0.22% | 0.89x |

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

- Persisted scans: 5249; predictions: 50730; observations: 3169960.
- Matured sampled outcomes across 1/6/24/48h: 149752; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51533160815 · **Generation:** 5249 · **Legacy run:** 51533160815
**Main quote time:** 2026-12-24T07:15:36.466319+00:00 · **Legacy report time:** 2026-12-24T07:16:30.607498+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47709.7 | 81.98 | +0.30% | 2.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03753 | 79.54 | +1.25% | 9.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1542.66 | 79.49 | +0.24% | 6.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 32.983 | 78.82 | +0.84% | 3.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 170.4249 | 75.07 | +0.23% | 4.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD | 0.0498931 | 71.64 | -0.00% | 3.76x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.78496 | 63.29 | +0.09% | 0.91x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 8 | PUMP/USD ⭐ | 0.002873 | 62.28 | +1.20% | 1.04x | STRONG 71/100 | HIGH 68/100 | Watch |
| 9 | ZEC/USD | 724.53 | 62.20 | +0.36% | 0.51x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD ⭐ | 59.6 | 60.84 | +0.13% | 1.08x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 11 | HYPE/USD | 69.24 | 59.84 | +0.09% | 0.37x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.2202 | 55.03 | +0.22% | 0.89x | MODERATE 58/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03769 | 81.77 | +1.25% | 9.01x | 14246 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47716 | 77.60 | +0.30% | 2.65x | 137233 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1544.8 | 71.61 | +0.24% | 6.74x | 43569 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 33.097 | 70.88 | +0.84% | 3.67x | 8598 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD ⭐ | 0.002876 | 68.34 | +1.20% | 1.04x | 5439 | STRONG 74/100 | HIGH 68/100 | Watch |
| 6 | TAO/USD ⭐ | 170.5688 | 58.51 | +0.23% | 4.64x | 9789 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 59.6 | 54.94 | +0.13% | 1.08x | 29878 | MODERATE 62/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD, NIGHT/USD, ETH/USD, VVV/USD, TAO/USD, PUMP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
