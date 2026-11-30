# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T16:35:21.882837+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46462495203
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 05f8086c41fb353effdcd326c3dbfd80ed61533b (atomic ledger/results publication)
**Ledger generation:** 2467 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 774.38 | 87.306 | 74.508 | +3.19% | -0.44% | 3.85x | 5.7 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XTEN/USD | 0.1441 | 70.702 | 53.972 | +2.78% | +4.05% | 0.65x | 6.9 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04932 | 69.552 | 65.845 | +5.27% | -0.74% | 1.74x | 14.2 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | LUNA/USD | 4.813e-05 | 66.490 | 62.001 | +4.56% | +0.84% | 1.03x | 2.1 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | 2Z/USD | 0.01719 | 66.390 | 67.490 | +9.63% | -0.64% | 1.21x | 17.7 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | XNY/USD | 0.004919 | 61.059 | 61.525 | +9.92% | +0.78% | 0.56x | 28.7 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.6407 | 55.054 | 43.000 | +1.59% | -0.59% | 6.68x | 1.6 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | BEAM/USD | 0.003382 | 53.262 | 54.259 | +11.84% | +1.23% | 0.29x | 44.1 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | WEAK 42/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | AKT/USD | 0.4781 | 46.253 | 34.118 | +1.25% | -0.08% | 2.26x | 12.6 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | W/USD | 0.00894 | 43.755 | 32.651 | +0.90% | +0.00% | 2.11x | 10.1 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ATOM/USD | 1.1821 | 39.133 | 38.638 | +1.76% | -0.38% | 1.24x | 11.0 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 92.37 | 32.135 | 37.825 | +0.83% | -0.50% | 0.68x | 6.5 | 2026-11-30T16:35:13.545728+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 74.508 | 774.38 | -0.44% | 3.85x |
| 2 | 2Z/USD | 67.490 | 0.01719 | -0.64% | 1.21x |
| 3 | SKY/USD | 65.845 | 0.04932 | -0.74% | 1.74x |
| 4 | LUNA/USD | 62.001 | 4.813e-05 | +0.84% | 1.03x |
| 5 | XNY/USD | 61.525 | 0.004919 | +0.78% | 0.56x |
| 6 | BEAM/USD | 54.259 | 0.003382 | +1.23% | 0.29x |
| 7 | XTEN/USD | 53.972 | 0.1441 | +4.05% | 0.65x |
| 8 | DOT/USD | 43.000 | 0.6407 | -0.59% | 6.68x |
| 9 | ATOM/USD | 38.638 | 1.1821 | -0.38% | 1.24x |
| 10 | AAVE/USD | 37.825 | 92.37 | -0.50% | 0.68x |
| 11 | AKT/USD | 34.118 | 0.4781 | -0.08% | 2.26x |
| 12 | W/USD | 32.651 | 0.00894 | +0.00% | 2.11x |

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

- Persisted scans: 2467; predictions: 21946; observations: 1494818.
- Matured sampled outcomes across 1/6/24/48h: 56901; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 193 (sampled only; not a success-rate estimate).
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

**Writer:** 46462495203 · **Generation:** 2467 · **Legacy run:** 46462495203
**Main quote time:** 2026-11-30T16:35:21.882837+00:00 · **Legacy report time:** 2026-11-30T16:36:21.331895+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 774.38 | 87.31 | -0.44% | 3.85x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | XTEN/USD | 0.1441 | 70.70 | +4.05% | 0.65x | MODERATE 65/100 | VERY_HIGH 80/100 | Watch |
| 3 | SKY/USD | 0.04932 | 69.55 | -0.74% | 1.74x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 4 | LUNA/USD ⭐ | 4.813e-05 | 66.49 | +0.84% | 1.03x | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 5 | 2Z/USD | 0.01719 | 66.39 | -0.64% | 1.21x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 6 | XNY/USD | 0.004919 | 61.06 | +0.78% | 0.56x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 7 | DOT/USD | 0.6407 | 55.05 | -0.59% | 6.68x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | BEAM/USD | 0.003382 | 53.26 | +1.23% | 0.29x | WEAK 42/100 | EXTREME 100/100 | Do nothing |
| 9 | AKT/USD | 0.4781 | 46.25 | -0.08% | 2.26x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 10 | W/USD | 0.00894 | 43.76 | +0.00% | 2.11x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 11 | ATOM/USD | 1.1821 | 39.13 | -0.38% | 1.24x | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | AAVE/USD | 92.37 | 32.13 | -0.50% | 0.68x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LUNA/USD ⭐ | 4.797e-05 | 61.68 | +0.84% | 1.03x | 1246 | MODERATE 66/100 | EXTREME 86/100 | Do nothing |
| 2 | FUN/USD | 0.01163 | 61.56 | +0.34% | 1.20x | 5475 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** LUNA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
