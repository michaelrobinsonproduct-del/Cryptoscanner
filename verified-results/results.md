# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T16:21:25.827958+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49843352051
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 679bd1c9eda60c5056a79dc76189cf0f41d38ac1 (atomic ledger/results publication)
**Ledger generation:** 4399 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.024185 | 87.420 | 66.267 | +6.65% | +1.23% | 2.99x | 19.4 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8032 | 72.980 | 66.485 | +5.96% | +1.25% | 1.03x | 21.2 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | VVV/USD | 23.646 | 69.761 | 63.082 | +2.73% | +0.52% | 1.41x | 9.3 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.59e-06 | 67.891 | 67.844 | +3.85% | +0.65% | 0.68x | 8.4 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 147.441 | 61.435 | 64.396 | +2.10% | +0.24% | 0.58x | 10.6 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LTC/USD | 40.74 | 55.738 | 54.784 | +0.32% | +0.57% | 0.81x | 4.9 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0982 | 53.534 | 51.986 | +1.87% | -0.10% | 1.21x | 10.2 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | XMR/USD | 350.92 | 47.107 | 49.530 | +0.46% | +0.30% | 0.61x | 17.4 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | BASED/USD | 0.05099 | 46.831 | 50.501 | +3.16% | +0.47% | 0.40x | 15.6 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.52 | 38.831 | 41.648 | +0.55% | -0.05% | 0.75x | 5.4 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | POL/USD | 0.05732 | 38.487 | 35.889 | +1.16% | -0.05% | 1.29x | 10.5 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | FIL/USD | 0.3813 | 37.859 | 39.615 | +1.65% | +0.85% | 0.40x | 7.9 | 2026-12-16T16:21:17.237313+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 67.844 | 3.59e-06 | +0.65% | 0.68x |
| 2 | TRUMP/USD | 66.485 | 0.8032 | +1.25% | 1.03x |
| 3 | SENT/USD | 66.267 | 0.024185 | +1.23% | 2.99x |
| 4 | TAO/USD | 64.396 | 147.441 | +0.24% | 0.58x |
| 5 | VVV/USD | 63.082 | 23.646 | +0.52% | 1.41x |
| 6 | LTC/USD | 54.784 | 40.74 | +0.57% | 0.81x |
| 7 | ENA/USD | 51.986 | 0.0982 | -0.10% | 1.21x |
| 8 | BASED/USD | 50.501 | 0.05099 | +0.47% | 0.40x |
| 9 | XMR/USD | 49.530 | 350.92 | +0.30% | 0.61x |
| 10 | AVAX/USD | 41.648 | 5.52 | -0.05% | 0.75x |
| 11 | FIL/USD | 39.615 | 0.3813 | +0.85% | 0.40x |
| 12 | POL/USD | 35.889 | 0.05732 | -0.05% | 1.29x |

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

- Persisted scans: 4399; predictions: 42681; observations: 2659452.
- Matured sampled outcomes across 1/6/24/48h: 125524; gap abstentions: 40051. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49843352051 · **Generation:** 4399 · **Legacy run:** 49843352051
**Main quote time:** 2026-12-16T16:21:25.827958+00:00 · **Legacy report time:** 2026-12-16T16:21:55.305462+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024185 | 87.42 | +1.23% | 2.99x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8032 | 72.98 | +1.25% | 1.03x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 3 | VVV/USD ⭐ | 23.646 | 69.76 | +0.52% | 1.41x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 3.59e-06 | 67.89 | +0.65% | 0.68x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 147.441 | 61.43 | +0.24% | 0.58x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 6 | LTC/USD | 40.74 | 55.74 | +0.57% | 0.81x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.0982 | 53.53 | -0.10% | 1.21x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | XMR/USD | 350.92 | 47.11 | +0.30% | 0.61x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | BASED/USD | 0.05099 | 46.83 | +0.47% | 0.40x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 10 | AVAX/USD | 5.52 | 38.83 | -0.05% | 0.75x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | POL/USD | 0.05732 | 38.49 | -0.05% | 1.29x | WEAK 24/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | FIL/USD | 0.3813 | 37.86 | +0.85% | 0.40x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024185 | 78.09 | +1.23% | 2.99x | 2125 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8015 | 77.05 | +1.25% | 1.03x | 5376 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 3 | VVV/USD ⭐ | 23.646 | 69.01 | +0.52% | 1.41x | 11230 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SENT/USD, TRUMP/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
