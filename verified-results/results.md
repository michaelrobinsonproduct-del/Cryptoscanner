# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T19:40:04.821614+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51420268932
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 45562a1ea618e0c1e8f5533e749693d035df71ac (atomic ledger/results publication)
**Ledger generation:** 5187 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.858 | 79.874 | 79.675 | +4.38% | +0.11% | 0.96x | 8.1 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 2 | MON/USD | 0.00826 | 76.403 | 58.351 | +3.38% | +0.61% | 2.85x | 12.1 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1279 | 73.016 | 77.013 | +5.18% | +0.00% | 0.60x | 15.6 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02283 | 62.861 | 40.302 | +2.42% | +1.51% | 4.12x | 21.9 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002696 | 60.379 | 52.888 | +2.63% | +1.24% | 1.13x | 11.1 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.1611 | 54.977 | 57.128 | +2.73% | +0.10% | 0.74x | 8.7 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 42.64 | 53.759 | 54.960 | +0.33% | -0.07% | 0.92x | 4.7 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | WLD/USD | 0.2552 | 43.757 | 50.133 | +2.45% | +0.16% | 0.28x | 7.9 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | VIRTUAL/USD | 0.3055 | 42.865 | 46.933 | +3.31% | +0.53% | 0.33x | 16.4 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | XTEN/USD | 0.1701 | 19.883 | 26.266 | +1.86% | +0.06% | 0.33x | 35.4 | 2026-12-23T19:39:58.429162+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 79.675 | 30.858 | +0.11% | 0.96x |
| 2 | ENA/USD | 77.013 | 0.1279 | +0.00% | 0.60x |
| 3 | MON/USD | 58.351 | 0.00826 | +0.61% | 2.85x |
| 4 | ONDO/USD | 57.128 | 0.1611 | +0.10% | 0.74x |
| 5 | LTC/USD | 54.960 | 42.64 | -0.07% | 0.92x |
| 6 | PUMP/USD | 52.888 | 0.002696 | +1.24% | 1.13x |
| 7 | WLD/USD | 50.133 | 0.2552 | +0.16% | 0.28x |
| 8 | VIRTUAL/USD | 46.933 | 0.3055 | +0.53% | 0.33x |
| 9 | KAS/USD | 40.302 | 0.02283 | +1.51% | 4.12x |
| 10 | XTEN/USD | 26.266 | 0.1701 | +0.06% | 0.33x |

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

- Persisted scans: 5187; predictions: 50109; observations: 3132639.
- Matured sampled outcomes across 1/6/24/48h: 147768; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1071 (sampled only; not a success-rate estimate).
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

**Writer:** 51420268932 · **Generation:** 5187 · **Legacy run:** 51420268932
**Main quote time:** 2026-12-23T19:40:04.821614+00:00 · **Legacy report time:** 2026-12-23T19:40:58.729044+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.858 | 79.87 | +0.11% | 0.96x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 2 | MON/USD ⭐ | 0.00826 | 76.40 | +0.61% | 2.85x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | ENA/USD | 0.1279 | 73.02 | +0.00% | 0.60x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | KAS/USD ⭐ | 0.02283 | 62.86 | +1.51% | 4.12x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002696 | 60.38 | +1.24% | 1.13x | STRONG 70/100 | HIGH 68/100 | Watch |
| 6 | ONDO/USD | 0.1611 | 54.98 | +0.10% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 42.64 | 53.76 | -0.07% | 0.92x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | WLD/USD | 0.2552 | 43.76 | +0.16% | 0.28x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 9 | VIRTUAL/USD | 0.3055 | 42.87 | +0.53% | 0.33x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 10 | XTEN/USD | 0.1701 | 19.88 | +0.06% | 0.33x | WEAK 15/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00826 | 77.37 | +0.36% | 2.82x | 7551 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | KAS/USD ⭐ | 0.02283 | 66.20 | +1.51% | 4.12x | 2909 | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002696 | 63.80 | +1.24% | 1.13x | 5330 | STRONG 72/100 | HIGH 68/100 | Watch |

**Same-run overlap:** MON/USD, KAS/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
