# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T19:20:17.399313+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51416255928
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 221357a8e6c595d09a73fc0a7f516ef106903a50 (atomic ledger/results publication)
**Ledger generation:** 5185 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.76 | 84.313 | 78.486 | +4.05% | -0.53% | 1.85x | 5.5 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1275 | 64.391 | 74.662 | +4.85% | -0.93% | 0.44x | 15.7 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | LTC/USD | 42.81 | 59.215 | 58.938 | +0.73% | +0.07% | 0.99x | 2.3 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 4 | MON/USD | 0.00819 | 52.994 | 52.211 | +2.50% | -1.09% | 1.62x | 12.2 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.1609 | 52.714 | 55.119 | +2.60% | -0.57% | 1.05x | 10.6 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | KAS/USD | 0.02254 | 37.189 | 34.108 | +1.12% | -0.40% | 1.51x | 17.8 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002661 | 32.625 | 43.227 | +1.29% | -0.60% | 0.24x | 11.3 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | WLD/USD | 0.2528 | 30.235 | 41.325 | +1.49% | -1.33% | 0.55x | 11.9 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 15/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | XTEN/USD | 0.1699 | 18.090 | 25.405 | +1.74% | +0.24% | 0.15x | 35.4 | 2026-12-23T19:20:11.044908+00:00 | Not calibrated | WEAK 24/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 78.486 | 30.76 | -0.53% | 1.85x |
| 2 | ENA/USD | 74.662 | 0.1275 | -0.93% | 0.44x |
| 3 | LTC/USD | 58.938 | 42.81 | +0.07% | 0.99x |
| 4 | ONDO/USD | 55.119 | 0.1609 | -0.57% | 1.05x |
| 5 | MON/USD | 52.211 | 0.00819 | -1.09% | 1.62x |
| 6 | PUMP/USD | 43.227 | 0.002661 | -0.60% | 0.24x |
| 7 | WLD/USD | 41.325 | 0.2528 | -1.33% | 0.55x |
| 8 | KAS/USD | 34.108 | 0.02254 | -0.40% | 1.51x |
| 9 | XTEN/USD | 25.405 | 0.1699 | +0.24% | 0.15x |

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

- Persisted scans: 5185; predictions: 50091; observations: 3131437.
- Matured sampled outcomes across 1/6/24/48h: 147710; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1069 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51416255928 · **Generation:** 5185 · **Legacy run:** 51416255928
**Main quote time:** 2026-12-23T19:20:17.399313+00:00 · **Legacy report time:** 2026-12-23T19:21:09.416173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.76 | 84.31 | -0.53% | 1.85x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1275 | 64.39 | -0.93% | 0.44x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | LTC/USD | 42.81 | 59.21 | +0.07% | 0.99x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 4 | MON/USD | 0.00819 | 52.99 | -1.09% | 1.62x | WEAK 41/100 | VERY_HIGH 71/100 | Watch |
| 5 | ONDO/USD | 0.1609 | 52.71 | -0.57% | 1.05x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | KAS/USD | 0.02254 | 37.19 | -0.40% | 1.51x | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | PUMP/USD | 0.002661 | 32.63 | -0.60% | 0.24x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | WLD/USD | 0.2528 | 30.23 | -1.33% | 0.55x | WEAK 15/100 | EXTREME 86/100 | Do nothing |
| 9 | XTEN/USD | 0.1699 | 18.09 | +0.24% | 0.15x | WEAK 24/100 | EXTREME 94/100 | Do nothing |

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
