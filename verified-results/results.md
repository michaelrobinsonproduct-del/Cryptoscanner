# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T11:22:15.817233+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50789117276
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d5709781ab79b476b1b4937f8484cee9d8cb8ebd (atomic ledger/results publication)
**Ledger generation:** 4877 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3329 | 80.858 | 65.250 | +6.73% | +0.12% | 2.61x | 21.1 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006236 | 64.415 | 66.775 | +5.68% | +0.32% | 0.60x | 8.0 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6842 | 61.236 | 47.697 | +2.52% | -0.29% | 3.59x | 4.4 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64857 | 54.807 | 39.876 | +0.34% | -0.01% | 5.01x | 0.3 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 4.918 | 45.866 | 35.505 | +0.37% | -0.93% | 7.31x | 6.1 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 6 | CC/USD | 0.07638 | 43.091 | 29.521 | +0.35% | +0.20% | 2.26x | 10.5 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00040212 | 39.177 | 30.012 | +1.55% | -1.17% | 3.18x | 25.2 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 3.8394 | 30.623 | 39.336 | +1.90% | -0.77% | 0.51x | 14.9 | 2026-12-21T11:22:10.569612+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 66.775 | 0.006236 | +0.32% | 0.60x |
| 2 | ENSO/USD | 65.250 | 0.3329 | +0.12% | 2.61x |
| 3 | PROS/USD | 47.697 | 0.6842 | -0.29% | 3.59x |
| 4 | AUD/USD | 39.876 | 0.64857 | -0.01% | 5.01x |
| 5 | PIEVERSE/USD | 39.336 | 3.8394 | -0.77% | 0.51x |
| 6 | INJ/USD | 35.505 | 4.918 | -0.93% | 7.31x |
| 7 | AKE/USD | 30.012 | 0.00040212 | -1.17% | 3.18x |
| 8 | CC/USD | 29.521 | 0.07638 | +0.20% | 2.26x |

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

- Persisted scans: 4877; predictions: 47784; observations: 2946828.
- Matured sampled outcomes across 1/6/24/48h: 140877; gap abstentions: 47275. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50789117276 · **Generation:** 4877 · **Legacy run:** 50789117276
**Main quote time:** 2026-12-21T11:22:15.817233+00:00 · **Legacy report time:** 2026-12-21T11:22:49.658779+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3329 | 80.86 | +0.12% | 2.61x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 2 | DRIFT/USD | 0.006236 | 64.41 | +0.32% | 0.60x | MODERATE 62/100 | VERY_HIGH 82/100 | Watch |
| 3 | PROS/USD | 0.6842 | 61.24 | -0.29% | 3.59x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 4 | AUD/USD | 0.64857 | 54.81 | -0.01% | 5.01x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 4.918 | 45.87 | -0.93% | 7.31x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 6 | CC/USD ⭐ | 0.07638 | 43.09 | +0.20% | 2.26x | STRONG 72/100 | HIGH 66/100 | Watch |
| 7 | AKE/USD | 0.00040212 | 39.18 | -1.17% | 3.18x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 8 | PIEVERSE/USD | 3.8394 | 30.62 | -0.77% | 0.51x | WEAK 15/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3391 | 69.83 | +0.12% | 2.61x | 1747 | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 2 | CC/USD ⭐ | 0.07638 | 31.27 | +0.20% | 2.26x | 2403 | STRONG 71/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ENSO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
