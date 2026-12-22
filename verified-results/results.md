# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T15:03:23.151171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51089368874
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** be9643be96ca09db0572a2fcbd7856c217be2728 (atomic ledger/results publication)
**Ledger generation:** 5032 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10214 | 103.030 | 91.366 | +5.97% | +0.29% | 2.02x | 10.8 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15243 | 84.441 | 72.924 | +3.22% | -0.53% | 2.42x | 9.2 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 45413.1 | 67.397 | 61.450 | +0.92% | +0.25% | 1.47x | 0.0 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.08257 | 66.362 | 54.179 | +2.88% | +0.70% | 1.87x | 9.7 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72673 | 54.937 | 54.187 | +3.16% | +0.17% | 0.99x | 22.3 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | BNB/USD | 443.31 | 45.950 | 37.301 | +0.53% | +0.13% | 1.80x | 6.5 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LTC/USD | 42.03 | 45.348 | 52.175 | +0.89% | -0.24% | 0.44x | 4.8 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.098247 | 44.630 | 44.119 | +2.87% | -0.50% | 1.30x | 17.7 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.279024 | 41.990 | 49.606 | +0.57% | +0.01% | 0.23x | 1.9 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DCR/USD | 7.463 | 40.580 | 42.531 | +2.23% | +0.05% | 0.78x | 8.0 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | CRV/USD | 0.1304 | 34.237 | 33.475 | +0.98% | +0.29% | 0.93x | 12.3 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | FET/USD | 0.0796 | 23.170 | 27.044 | +0.76% | +0.00% | 0.61x | 25.1 | 2026-12-22T15:03:16.742532+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.366 | 0.10214 | +0.29% | 2.02x |
| 2 | ONDO/USD | 72.924 | 0.15243 | -0.53% | 2.42x |
| 3 | XBT/USD | 61.450 | 45413.1 | +0.25% | 1.47x |
| 4 | DGAI/USD | 54.187 | 0.72673 | +0.17% | 0.99x |
| 5 | CC/USD | 54.179 | 0.08257 | +0.70% | 1.87x |
| 6 | LTC/USD | 52.175 | 42.03 | -0.24% | 0.44x |
| 7 | TRX/USD | 49.606 | 0.279024 | +0.01% | 0.23x |
| 8 | CAP/USD | 44.119 | 0.098247 | -0.50% | 1.30x |
| 9 | DCR/USD | 42.531 | 7.463 | +0.05% | 0.78x |
| 10 | BNB/USD | 37.301 | 443.31 | +0.13% | 1.80x |
| 11 | CRV/USD | 33.475 | 0.1304 | +0.29% | 0.93x |
| 12 | FET/USD | 27.044 | 0.0796 | +0.00% | 0.61x |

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

- Persisted scans: 5032; predictions: 49029; observations: 3039850.
- Matured sampled outcomes across 1/6/24/48h: 143430; gap abstentions: 48996. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51089368874 · **Generation:** 5032 · **Legacy run:** 51089368874
**Main quote time:** 2026-12-22T15:03:23.151171+00:00 · **Legacy report time:** 2026-12-22T15:04:08.316755+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10214 | 103.03 | +0.29% | 2.02x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD | 0.15243 | 84.44 | -0.53% | 2.42x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD ⭐ | 45413.1 | 67.40 | +0.25% | 1.47x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.08257 | 66.36 | +0.70% | 1.87x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | DGAI/USD | 0.72673 | 54.94 | +0.17% | 0.99x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 6 | BNB/USD | 443.31 | 45.95 | +0.13% | 1.80x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD | 42.03 | 45.35 | -0.24% | 0.44x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CAP/USD | 0.098247 | 44.63 | -0.50% | 1.30x | WEAK 27/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | TRX/USD | 0.279024 | 41.99 | +0.01% | 0.23x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 10 | DCR/USD | 7.463 | 40.58 | +0.05% | 0.78x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 11 | CRV/USD | 0.1304 | 34.24 | +0.29% | 0.93x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 12 | FET/USD | 0.0796 | 23.17 | +0.00% | 0.61x | WEAK 22/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10233 | 91.24 | +0.29% | 2.02x | 13250 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08256 | 67.30 | +0.70% | 1.87x | 7105 | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 45406.5 | 62.57 | +0.25% | 1.47x | 154519 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, XBT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
