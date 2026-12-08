# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T21:18:32.674899+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48162926284
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72416174a9fa64f43b67baf3f3de736d533f6d43 (atomic ledger/results publication)
**Ledger generation:** 3454 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.8 | 98.508 | 96.471 | +7.90% | -0.33% | 1.37x | 7.1 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.77e-06 | 93.185 | 79.381 | +5.01% | -0.24% | 3.74x | 5.3 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 765.7 | 79.881 | 79.281 | +3.52% | +1.55% | 0.28x | 0.8 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 59.94 | 73.548 | 64.115 | +1.42% | +0.22% | 1.83x | 1.7 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 35.32 | 70.277 | 59.379 | +0.83% | +0.09% | 2.05x | 2.8 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 59.58 | 67.928 | 75.128 | +3.12% | -0.13% | 0.35x | 3.4 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78975 | 60.231 | 57.561 | +0.37% | -0.02% | 1.28x | 0.1 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRX/USD | 0.268712 | 58.512 | 43.125 | +1.07% | +0.08% | 4.05x | 2.0 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0490151 | 55.380 | 61.841 | +0.98% | +0.09% | 0.31x | 0.0 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | QNT/USD | 120.2 | 49.171 | 48.006 | +1.55% | -0.31% | 1.27x | 4.2 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | WEAK 35/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5319 | 44.423 | 38.099 | +0.89% | +0.25% | 1.51x | 1.9 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ONDO/USD | 0.22628 | 29.745 | 34.170 | +0.35% | +0.25% | 0.43x | 7.5 | 2026-12-08T21:18:24.799140+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.471 | 340.8 | -0.33% | 1.37x |
| 2 | PEPE/USD | 79.381 | 3.77e-06 | -0.24% | 3.74x |
| 3 | ZEC/USD | 79.281 | 765.7 | +1.55% | 0.28x |
| 4 | HYPE/USD | 75.128 | 59.58 | -0.13% | 0.35x |
| 5 | SOL/USD | 64.115 | 59.94 | +0.22% | 1.83x |
| 6 | XDG/USD | 61.841 | 0.0490151 | +0.09% | 0.31x |
| 7 | LTC/USD | 59.379 | 35.32 | +0.09% | 2.05x |
| 8 | XRP/USD | 57.561 | 0.78975 | -0.02% | 1.28x |
| 9 | QNT/USD | 48.006 | 120.2 | -0.31% | 1.27x |
| 10 | TRX/USD | 43.125 | 0.268712 | +0.08% | 4.05x |
| 11 | DOT/USD | 38.099 | 0.5319 | +0.25% | 1.51x |
| 12 | ONDO/USD | 34.170 | 0.22628 | +0.25% | 0.43x |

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

- Persisted scans: 3454; predictions: 32365; observations: 2094369.
- Matured sampled outcomes across 1/6/24/48h: 91915; gap abstentions: 34926. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48162926284 · **Generation:** 3454 · **Legacy run:** 48162926284
**Main quote time:** 2026-12-08T21:18:32.674899+00:00 · **Legacy report time:** 2026-12-08T21:18:58.955377+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 340.8 | 98.51 | -0.33% | 1.37x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.77e-06 | 93.19 | -0.24% | 3.74x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 765.7 | 79.88 | +1.55% | 0.28x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD ⭐ | 59.94 | 73.55 | +0.22% | 1.83x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD | 35.32 | 70.28 | +0.09% | 2.05x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 59.58 | 67.93 | -0.13% | 0.35x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.78975 | 60.23 | -0.02% | 1.28x | WEAK 40/100 | HIGH 61/100 | Watch |
| 8 | TRX/USD | 0.268712 | 58.51 | +0.08% | 4.05x | STRONG 74/100 | HIGH 60/100 | Watch |
| 9 | XDG/USD | 0.0490151 | 55.38 | +0.09% | 0.31x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | QNT/USD | 120.2 | 49.17 | -0.31% | 1.27x | WEAK 35/100 | HIGH 61/100 | Watch |
| 11 | DOT/USD | 0.5319 | 44.42 | +0.25% | 1.51x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 12 | ONDO/USD | 0.22628 | 29.74 | +0.25% | 0.43x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.93 | 69.51 | +0.22% | 1.83x | 40877 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
