# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T17:52:58.423210+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50862140515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9c372c51edbacba877160b0ba0f95fc6f2d34927 (atomic ledger/results publication)
**Ledger generation:** 4906 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.02745 | 73.252 | 61.970 | +7.99% | +3.46% | 0.40x | 32.9 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 97/100 | Do nothing | WATCH |
| 2 | AUD/USD | 0.64858 | 55.274 | 39.965 | +0.34% | +0.06% | 2.56x | 1.2 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.3227 | 54.142 | 47.620 | +3.46% | +0.12% | 1.59x | 15.5 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04555 | 53.360 | 44.330 | +2.18% | +1.70% | 1.05x | 6.6 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 5 | FUN/USD | 0.00843 | 52.706 | 60.630 | +5.11% | +0.24% | 0.09x | 11.9 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.093055 | 29.509 | 31.039 | +1.43% | +0.11% | 0.79x | 19.9 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | XCN/USD | 0.002561 | 24.846 | 25.196 | +0.35% | +0.00% | 0.96x | 19.5 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | PROS/USD | 0.6716 | 16.310 | 24.602 | +0.63% | -0.90% | 0.62x | 23.8 | 2026-12-21T17:52:55.007857+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 61.970 | 0.02745 | +3.46% | 0.40x |
| 2 | FUN/USD | 60.630 | 0.00843 | +0.24% | 0.09x |
| 3 | ENSO/USD | 47.620 | 0.3227 | +0.12% | 1.59x |
| 4 | SKY/USD | 44.330 | 0.04555 | +1.70% | 1.05x |
| 5 | AUD/USD | 39.965 | 0.64858 | +0.06% | 2.56x |
| 6 | CAP/USD | 31.039 | 0.093055 | +0.11% | 0.79x |
| 7 | XCN/USD | 25.196 | 0.002561 | +0.00% | 0.96x |
| 8 | PROS/USD | 24.602 | 0.6716 | -0.90% | 0.62x |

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

- Persisted scans: 4906; predictions: 47953; observations: 2964344.
- Matured sampled outcomes across 1/6/24/48h: 141251; gap abstentions: 47874. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50862140515 · **Generation:** 4906 · **Legacy run:** 50862140515
**Main quote time:** 2026-12-21T17:52:58.423210+00:00 · **Legacy report time:** 2026-12-21T17:53:40.243277+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02745 | 73.25 | +3.46% | 0.40x | MODERATE 57/100 | EXTREME 97/100 | Do nothing |
| 2 | AUD/USD ⭐ | 0.64858 | 55.27 | +0.06% | 2.56x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | ENSO/USD ⭐ | 0.3227 | 54.14 | +0.12% | 1.59x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | SKY/USD ⭐ | 0.04555 | 53.36 | +1.70% | 1.05x | STRONG 72/100 | HIGH 67/100 | Watch |
| 5 | FUN/USD | 0.00843 | 52.71 | +0.24% | 0.09x | MODERATE 51/100 | EXTREME 88/100 | Do nothing |
| 6 | CAP/USD | 0.093055 | 29.51 | +0.11% | 0.79x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | XCN/USD | 0.002561 | 24.85 | +0.00% | 0.96x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | PROS/USD | 0.6716 | 16.31 | -0.90% | 0.62x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3227 | 66.96 | +0.12% | 1.59x | 3467 | STRONG 78/100 | HIGH 67/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04555 | 56.70 | +1.70% | 1.05x | 3628 | STRONG 73/100 | HIGH 67/100 | Watch |
| 3 | AUD/USD ⭐ | 0.64858 | 49.65 | +0.06% | 2.56x | 3991 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AUD/USD, ENSO/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
