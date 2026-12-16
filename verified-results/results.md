# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T11:49:53.859796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49788811950
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6cdb4d58bbab5d3d1900fe5d1d33891c25ba962e (atomic ledger/results publication)
**Ledger generation:** 4377 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.205 | 114.647 | 92.867 | +9.50% | +1.36% | 25.91x | 8.3 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 151.2104 | 82.395 | 85.422 | +4.71% | -0.26% | 0.83x | 5.1 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | LTC/USD | 41.11 | 68.351 | 61.185 | +1.23% | -0.75% | 2.09x | 4.9 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BASED/USD | 0.05181 | 68.351 | 59.014 | +4.81% | -1.13% | 5.79x | 21.2 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8084 | 66.851 | 75.929 | +6.65% | -0.10% | 0.14x | 7.4 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.99 | 65.189 | 76.337 | +3.16% | -0.42% | 0.10x | 1.6 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.6311 | 61.904 | 48.374 | +1.65% | +0.85% | 1.93x | 1.8 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 55.29 | 60.848 | 60.097 | +0.86% | -0.05% | 1.10x | 1.8 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XMR/USD | 354.37 | 56.310 | 58.500 | +1.45% | +0.45% | 0.55x | 13.3 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TRX/USD | 0.281403 | 42.149 | 47.167 | +0.95% | +0.02% | 0.49x | 0.0 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.120053 | 39.625 | 43.980 | +0.50% | -0.32% | 0.73x | 4.3 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5383 | 34.399 | 42.087 | +0.88% | -0.97% | 0.72x | 1.9 | 2026-12-16T11:49:45.760485+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.867 | 25.205 | +1.36% | 25.91x |
| 2 | TAO/USD | 85.422 | 151.2104 | -0.26% | 0.83x |
| 3 | HYPE/USD | 76.337 | 63.99 | -0.42% | 0.10x |
| 4 | TRUMP/USD | 75.929 | 0.8084 | -0.10% | 0.14x |
| 5 | LTC/USD | 61.185 | 41.11 | -0.75% | 2.09x |
| 6 | SOL/USD | 60.097 | 55.29 | -0.05% | 1.10x |
| 7 | BASED/USD | 59.014 | 0.05181 | -1.13% | 5.79x |
| 8 | XMR/USD | 58.500 | 354.37 | +0.45% | 0.55x |
| 9 | PEARL/USD | 48.374 | 1.6311 | +0.85% | 1.93x |
| 10 | TRX/USD | 47.167 | 0.281403 | +0.02% | 0.49x |
| 11 | ADA/USD | 43.980 | 0.120053 | -0.32% | 0.73x |
| 12 | DOT/USD | 42.087 | 0.5383 | -0.97% | 0.72x |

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

- Persisted scans: 4377; predictions: 42418; observations: 2646230.
- Matured sampled outcomes across 1/6/24/48h: 124625; gap abstentions: 39731. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49788811950 · **Generation:** 4377 · **Legacy run:** 49788811950
**Main quote time:** 2026-12-16T11:49:53.859796+00:00 · **Legacy report time:** 2026-12-16T11:50:24.412456+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.205 | 114.65 | +1.36% | 25.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 151.2104 | 82.39 | -0.26% | 0.83x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | LTC/USD | 41.11 | 68.35 | -0.75% | 2.09x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | BASED/USD | 0.05181 | 68.35 | -1.13% | 5.79x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 5 | TRUMP/USD | 0.8084 | 66.85 | -0.10% | 0.14x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 6 | HYPE/USD | 63.99 | 65.19 | -0.42% | 0.10x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | PEARL/USD | 1.6311 | 61.90 | +0.85% | 1.93x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 55.29 | 60.85 | -0.05% | 1.10x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | XMR/USD | 354.37 | 56.31 | +0.45% | 0.55x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 10 | TRX/USD | 0.281403 | 42.15 | +0.02% | 0.49x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.120053 | 39.63 | -0.32% | 0.73x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DOT/USD | 0.5383 | 34.40 | -0.97% | 0.72x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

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
