# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T19:39:57.393119+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46301663958
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 83701c80cd902a3d6ceb634751d80963217c5274 (atomic ledger/results publication)
**Ledger generation:** 2344 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05504 | 98.930 | 80.270 | +4.52% | +0.73% | 3.74x | 12.7 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 754.71 | 85.178 | 88.340 | +4.93% | +0.03% | 0.67x | 2.4 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.64 | 84.940 | 86.827 | +4.66% | -0.44% | 1.03x | 1.5 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0579951 | 79.595 | 66.131 | +2.27% | -0.31% | 3.30x | 0.0 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DRV/USD | 0.37309 | 76.559 | 72.650 | +7.87% | -0.34% | 1.56x | 10.2 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002691 | 70.740 | 71.661 | +5.99% | -0.30% | 1.06x | 11.1 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ZRO/USD | 1.142 | 67.610 | 72.511 | +7.74% | +0.71% | 0.16x | 17.5 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | TAO/USD | 186.2776 | 66.118 | 68.407 | +2.46% | -0.30% | 0.92x | 5.4 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRUST/USD | 0.05072 | 65.972 | 67.997 | +8.35% | -0.66% | 1.13x | 15.8 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | LIGHTER/USD | 2.856 | 64.372 | 71.818 | +11.87% | -0.17% | 0.34x | 14.0 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | SOL/USD | 72.16 | 62.980 | 70.993 | +2.38% | -0.36% | 0.38x | 1.4 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.522e-06 | 62.881 | 74.011 | +4.32% | -0.31% | 0.04x | 2.8 | 2026-11-29T19:39:49.380076+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 88.340 | 754.71 | +0.03% | 0.67x |
| 2 | HYPE/USD | 86.827 | 65.64 | -0.44% | 1.03x |
| 3 | NIGHT/USD | 80.270 | 0.05504 | +0.73% | 3.74x |
| 4 | PEPE/USD | 74.011 | 3.522e-06 | -0.31% | 0.04x |
| 5 | DRV/USD | 72.650 | 0.37309 | -0.34% | 1.56x |
| 6 | ZRO/USD | 72.511 | 1.142 | +0.71% | 0.16x |
| 7 | LIGHTER/USD | 71.818 | 2.856 | -0.17% | 0.34x |
| 8 | PUMP/USD | 71.661 | 0.002691 | -0.30% | 1.06x |
| 9 | SOL/USD | 70.993 | 72.16 | -0.36% | 0.38x |
| 10 | TAO/USD | 68.407 | 186.2776 | -0.30% | 0.92x |
| 11 | TRUST/USD | 67.997 | 0.05072 | -0.66% | 1.13x |
| 12 | XDG/USD | 66.131 | 0.0579951 | -0.31% | 3.30x |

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

- Persisted scans: 2344; predictions: 20541; observations: 1419910.
- Matured sampled outcomes across 1/6/24/48h: 52112; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 169 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46301663958 · **Generation:** 2344 · **Legacy run:** 46301663958
**Main quote time:** 2026-11-29T19:39:57.393119+00:00 · **Legacy report time:** 2026-11-29T19:41:00.399928+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05504 | 98.93 | +0.73% | 3.74x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 754.71 | 85.18 | +0.03% | 0.67x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 65.64 | 84.94 | -0.44% | 1.03x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | XDG/USD | 0.0579951 | 79.59 | -0.31% | 3.30x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | DRV/USD | 0.37309 | 76.56 | -0.34% | 1.56x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 6 | PUMP/USD | 0.002691 | 70.74 | -0.30% | 1.06x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 7 | ZRO/USD | 1.142 | 67.61 | +0.71% | 0.16x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 8 | TAO/USD | 186.2776 | 66.12 | -0.30% | 0.92x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | TRUST/USD | 0.05072 | 65.97 | -0.66% | 1.13x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 10 | LIGHTER/USD | 2.856 | 64.37 | -0.17% | 0.34x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 11 | SOL/USD | 72.16 | 62.98 | -0.36% | 0.38x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | PEPE/USD | 3.522e-06 | 62.88 | -0.31% | 0.04x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05503 | 100.00 | +0.31% | 3.91x | 21254 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | JUP/USD | 0.24941 | 74.49 | +0.29% | 1.51x | 2631 | STRONG 77/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
