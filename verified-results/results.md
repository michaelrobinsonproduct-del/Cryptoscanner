# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T16:14:14.625674+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46458610619
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 17032714d0d0c17634f2b795f84f8a58d8a17d95 (atomic ledger/results publication)
**Ledger generation:** 2465 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.0786 | 80.616 | 69.744 | +8.77% | +0.31% | 1.93x | 21.5 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ZEC/USD | 773.31 | 80.345 | 73.829 | +3.05% | +0.20% | 1.55x | 5.0 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SKY/USD | 0.04963 | 75.073 | 73.832 | +5.93% | -0.34% | 1.30x | 8.1 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.01756 | 66.075 | 59.179 | +11.99% | +1.52% | 0.93x | 34.3 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | SYRUP/USD | 0.07169 | 62.268 | 50.538 | +4.34% | -0.65% | 3.32x | 22.4 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | XDG/USD | 0.0576963 | 61.923 | 55.513 | +0.45% | +0.01% | 1.64x | 2.1 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CAP/USD | 0.092992 | 58.955 | 42.056 | +1.89% | +2.26% | 1.56x | 6.1 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 8 | FUN/USD | 0.01157 | 54.293 | 45.676 | +2.48% | +0.70% | 1.51x | 8.6 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ATOM/USD | 1.1822 | 53.957 | 39.084 | +1.77% | -0.03% | 7.19x | 10.2 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.9619 | 52.640 | 55.499 | +0.26% | +0.32% | 0.55x | 2.7 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.642 | 50.657 | 44.265 | +1.79% | +0.27% | 1.51x | 1.6 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | DRV/USD | 0.37305 | 45.100 | 31.839 | +0.52% | -0.35% | 2.59x | 13.9 | 2026-11-30T16:14:06.403571+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 73.832 | 0.04963 | -0.34% | 1.30x |
| 2 | ZEC/USD | 73.829 | 773.31 | +0.20% | 1.55x |
| 3 | USELESS/USD | 69.744 | 0.0786 | +0.31% | 1.93x |
| 4 | 2Z/USD | 59.179 | 0.01756 | +1.52% | 0.93x |
| 5 | XDG/USD | 55.513 | 0.0576963 | +0.01% | 1.64x |
| 6 | NEAR/USD | 55.499 | 2.9619 | +0.32% | 0.55x |
| 7 | SYRUP/USD | 50.538 | 0.07169 | -0.65% | 3.32x |
| 8 | FUN/USD | 45.676 | 0.01157 | +0.70% | 1.51x |
| 9 | DOT/USD | 44.265 | 0.642 | +0.27% | 1.51x |
| 10 | CAP/USD | 42.056 | 0.092992 | +2.26% | 1.56x |
| 11 | ATOM/USD | 39.084 | 1.1822 | -0.03% | 7.19x |
| 12 | DRV/USD | 31.839 | 0.37305 | -0.35% | 2.59x |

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

- Persisted scans: 2465; predictions: 21922; observations: 1493598.
- Matured sampled outcomes across 1/6/24/48h: 56810; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 190 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46458610619 · **Generation:** 2465 · **Legacy run:** 46458610619
**Main quote time:** 2026-11-30T16:14:14.625674+00:00 · **Legacy report time:** 2026-11-30T16:14:59.929484+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0786 | 80.62 | +0.31% | 1.93x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 2 | ZEC/USD ⭐ | 773.31 | 80.35 | +0.20% | 1.55x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD | 0.04963 | 75.07 | -0.34% | 1.30x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 4 | 2Z/USD | 0.01756 | 66.08 | +1.52% | 0.93x | MODERATE 53/100 | EXTREME 86/100 | Do nothing |
| 5 | SYRUP/USD | 0.07169 | 62.27 | -0.65% | 3.32x | MODERATE 51/100 | EXTREME 85/100 | Do nothing |
| 6 | XDG/USD | 0.0576963 | 61.92 | +0.01% | 1.64x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | CAP/USD ⭐ | 0.092992 | 58.95 | +2.26% | 1.56x | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 8 | FUN/USD ⭐ | 0.01157 | 54.29 | +0.70% | 1.51x | STRONG 82/100 | HIGH 60/100 | Consider small entry |
| 9 | ATOM/USD | 1.1822 | 53.96 | -0.03% | 7.19x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 10 | NEAR/USD | 2.9619 | 52.64 | +0.32% | 0.55x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD ⭐ | 0.642 | 50.66 | +0.27% | 1.51x | STRONG 80/100 | HIGH 60/100 | Consider small entry |
| 12 | DRV/USD | 0.37305 | 45.10 | -0.35% | 2.59x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 773.24 | 76.82 | +0.20% | 1.55x | 24609 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.0786 | 76.04 | +0.31% | 1.93x | 2410 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | FUN/USD ⭐ | 0.01157 | 57.48 | +0.70% | 1.51x | 5508 | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 4 | CAP/USD ⭐ | 0.0931 | 56.27 | +2.26% | 1.56x | 5319 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 5 | DOT/USD ⭐ | 0.6422 | 53.87 | +0.27% | 1.51x | 8304 | STRONG 82/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** USELESS/USD, ZEC/USD, CAP/USD, FUN/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
