# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T02:54:21.593125+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46343252269
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 20e4f69736f22e701d6fc4565124836645d6d78f (atomic ledger/results publication)
**Ledger generation:** 2387 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.569e-06 | 82.268 | 64.575 | +2.82% | +0.54% | 5.04x | 5.6 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1671.54 | 79.090 | 62.162 | +1.03% | +0.39% | 3.11x | 0.1 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 60417.9 | 76.975 | 60.408 | +0.77% | +0.31% | 4.34x | 0.0 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 71.89 | 75.877 | 59.899 | +0.80% | +0.20% | 3.56x | 1.4 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94385 | 74.764 | 58.917 | +0.65% | +0.17% | 4.46x | 1.3 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6592 | 73.317 | 57.326 | +0.55% | +0.20% | 3.68x | 3.0 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 186.4088 | 72.071 | 56.660 | +0.63% | +0.26% | 2.41x | 5.4 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ZEC/USD | 768.75 | 70.403 | 69.298 | +2.44% | +0.00% | 1.11x | 5.6 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 9.18099 | 65.701 | 52.148 | +0.37% | +0.10% | 2.30x | 3.1 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.055 | 64.211 | 69.084 | +6.05% | +0.62% | 0.20x | 9.1 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.9892 | 60.608 | 61.141 | +1.19% | +0.45% | 0.72x | 4.4 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0577943 | 58.326 | 57.627 | +0.62% | +0.28% | 0.93x | 0.4 | 2026-11-30T02:54:15.401222+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.298 | 768.75 | +0.00% | 1.11x |
| 2 | ZAMA/USD | 69.084 | 0.055 | +0.62% | 0.20x |
| 3 | PEPE/USD | 64.575 | 3.569e-06 | +0.54% | 5.04x |
| 4 | ETH/USD | 62.162 | 1671.54 | +0.39% | 3.11x |
| 5 | NEAR/USD | 61.141 | 2.9892 | +0.45% | 0.72x |
| 6 | XBT/USD | 60.408 | 60417.9 | +0.31% | 4.34x |
| 7 | SOL/USD | 59.899 | 71.89 | +0.20% | 3.56x |
| 8 | XRP/USD | 58.917 | 0.94385 | +0.17% | 4.46x |
| 9 | XDG/USD | 57.627 | 0.0577943 | +0.28% | 0.93x |
| 10 | SUI/USD | 57.326 | 0.6592 | +0.20% | 3.68x |
| 11 | TAO/USD | 56.660 | 186.4088 | +0.26% | 2.41x |
| 12 | LINK/USD | 52.148 | 9.18099 | +0.10% | 2.30x |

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

- Persisted scans: 2387; predictions: 20993; observations: 1446097.
- Matured sampled outcomes across 1/6/24/48h: 53899; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46343252269 · **Generation:** 2387 · **Legacy run:** 46343252269
**Main quote time:** 2026-11-30T02:54:21.593125+00:00 · **Legacy report time:** 2026-11-30T02:55:25.010174+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.569e-06 | 82.27 | +0.54% | 5.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1671.54 | 79.09 | +0.39% | 3.11x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 60417.9 | 76.97 | +0.31% | 4.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 71.89 | 75.88 | +0.20% | 3.56x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.94385 | 74.76 | +0.17% | 4.46x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6592 | 73.32 | +0.20% | 3.68x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD ⭐ | 186.4088 | 72.07 | +0.26% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ZEC/USD | 768.75 | 70.40 | +0.00% | 1.11x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 9.18099 | 65.70 | +0.10% | 2.30x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | ZAMA/USD | 0.055 | 64.21 | +0.62% | 0.20x | MODERATE 62/100 | VERY_HIGH 82/100 | Watch |
| 11 | NEAR/USD | 2.9892 | 60.61 | +0.45% | 0.72x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0577943 | 58.33 | +0.28% | 0.93x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.565e-06 | 84.30 | +0.62% | 10.48x | 8435 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 60393.7 | 69.15 | +0.13% | 4.42x | 147611 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.94345 | 66.37 | +0.33% | 8.43x | 21351 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 71.9 | 65.76 | +0.14% | 2.59x | 38497 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6592 | 61.11 | +0.20% | 3.17x | 6211 | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD ⭐ | 186.4025 | 55.41 | +0.16% | 1.61x | 7977 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, XBT/USD, SOL/USD, XRP/USD, SUI/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
