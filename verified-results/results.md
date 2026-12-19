# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T09:17:30.794944+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50469074059
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4a5ca5548f1fbccdfdfd19fab7d50582b1c23807 (atomic ledger/results publication)
**Ledger generation:** 4667 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6228 | 97.939 | 91.559 | +5.45% | +0.29% | 1.49x | 3.2 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 179.1127 | 95.603 | 97.035 | +9.07% | +0.60% | 0.56x | 5.9 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0500942 | 94.114 | 79.072 | +4.60% | +0.01% | 3.50x | 0.6 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.188e-06 | 92.717 | 91.882 | +5.78% | -0.55% | 1.36x | 2.4 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 43.46 | 89.225 | 79.699 | +4.02% | +0.23% | 1.84x | 6.9 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | NIGHT/USD | 0.03972 | 86.133 | 96.893 | +10.70% | -0.40% | 0.12x | 2.5 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ADA/USD | 0.136013 | 85.746 | 74.932 | +3.75% | +0.38% | 1.89x | 6.9 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | LINK/USD | 8.00197 | 82.118 | 68.602 | +2.13% | +0.15% | 2.28x | 2.7 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1565.55 | 81.520 | 78.516 | +3.36% | -0.22% | 1.41x | 0.1 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 60.31 | 81.253 | 85.961 | +4.54% | -0.17% | 0.61x | 1.7 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2611 | 77.549 | 79.512 | +11.30% | +0.23% | 0.69x | 11.5 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.7965 | 72.760 | 78.981 | +3.43% | +0.06% | 0.35x | 0.1 | 2026-12-19T09:17:24.241614+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.035 | 179.1127 | +0.60% | 0.56x |
| 2 | NIGHT/USD | 96.893 | 0.03972 | -0.40% | 0.12x |
| 3 | PEPE/USD | 91.882 | 4.188e-06 | -0.55% | 1.36x |
| 4 | SUI/USD | 91.559 | 0.6228 | +0.29% | 1.49x |
| 5 | SOL/USD | 85.961 | 60.31 | -0.17% | 0.61x |
| 6 | LTC/USD | 79.699 | 43.46 | +0.23% | 1.84x |
| 7 | WLD/USD | 79.512 | 0.2611 | +0.23% | 0.69x |
| 8 | XDG/USD | 79.072 | 0.0500942 | +0.01% | 3.50x |
| 9 | XRP/USD | 78.981 | 0.7965 | +0.06% | 0.35x |
| 10 | ETH/USD | 78.516 | 1565.55 | -0.22% | 1.41x |
| 11 | ADA/USD | 74.932 | 0.136013 | +0.38% | 1.89x |
| 12 | LINK/USD | 68.602 | 8.00197 | +0.15% | 2.28x |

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

- Persisted scans: 4667; predictions: 45868; observations: 2820273.
- Matured sampled outcomes across 1/6/24/48h: 135730; gap abstentions: 43891. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50469074059 · **Generation:** 4667 · **Legacy run:** 50469074059
**Main quote time:** 2026-12-19T09:17:30.794944+00:00 · **Legacy report time:** 2026-12-19T09:18:05.845887+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6228 | 97.94 | +0.29% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD | 179.1127 | 95.60 | +0.60% | 0.56x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | XDG/USD | 0.0500942 | 94.11 | +0.01% | 3.50x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 4.188e-06 | 92.72 | -0.55% | 1.36x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD ⭐ | 43.46 | 89.22 | +0.23% | 1.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD | 0.03972 | 86.13 | -0.40% | 0.12x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 7 | ADA/USD | 0.136013 | 85.75 | +0.38% | 1.89x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 8 | LINK/USD | 8.00197 | 82.12 | +0.15% | 2.28x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1565.55 | 81.52 | -0.22% | 1.41x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 60.31 | 81.25 | -0.17% | 0.61x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 11 | WLD/USD | 0.2611 | 77.55 | +0.23% | 0.69x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.7965 | 72.76 | +0.06% | 0.35x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6228 | 96.42 | +0.29% | 1.49x | 7532 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 43.57 | 94.86 | +0.23% | 1.84x | 17608 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SUI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
