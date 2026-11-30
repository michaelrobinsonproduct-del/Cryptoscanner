# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T17:15:14.635424+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46470118976
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4842017b9d347372e4d376c8f796477cb4461056 (atomic ledger/results publication)
**Ledger generation:** 2471 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7396 | 87.358 | 60.200 | +4.32% | +2.50% | 2.46x | 9.5 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | STRONG 99/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0582055 | 78.739 | 60.610 | +1.34% | +0.63% | 4.42x | 4.5 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | 2Z/USD | 0.01752 | 70.471 | 59.460 | +11.73% | +1.27% | 1.47x | 33.9 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ZEC/USD | 777.94 | 69.303 | 77.201 | +3.67% | +0.27% | 0.08x | 6.9 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9923 | 63.387 | 60.542 | +1.29% | +0.87% | 0.85x | 7.0 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.495e-06 | 63.343 | 44.305 | +0.69% | +0.81% | 5.05x | 5.7 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04932 | 57.698 | 66.824 | +5.27% | +0.00% | 0.09x | 12.2 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | AVAX/USD | 6.424 | 53.178 | 44.949 | +0.60% | +0.63% | 1.51x | 6.2 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DOT/USD | 0.6456 | 51.417 | 48.598 | +2.36% | +0.65% | 0.95x | 1.5 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ADA/USD | 0.144548 | 44.570 | 46.955 | +0.29% | +0.62% | 0.45x | 4.8 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BEAM/USD | 0.003299 | 40.215 | 56.602 | +9.09% | -1.49% | 0.11x | 39.3 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 93 | 38.013 | 42.712 | +1.52% | +0.39% | 0.34x | 6.5 | 2026-11-30T17:15:06.414685+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.201 | 777.94 | +0.27% | 0.08x |
| 2 | SKY/USD | 66.824 | 0.04932 | +0.00% | 0.09x |
| 3 | XDG/USD | 60.610 | 0.0582055 | +0.63% | 4.42x |
| 4 | NEAR/USD | 60.542 | 2.9923 | +0.87% | 0.85x |
| 5 | TRUMP/USD | 60.200 | 0.7396 | +2.50% | 2.46x |
| 6 | 2Z/USD | 59.460 | 0.01752 | +1.27% | 1.47x |
| 7 | BEAM/USD | 56.602 | 0.003299 | -1.49% | 0.11x |
| 8 | DOT/USD | 48.598 | 0.6456 | +0.65% | 0.95x |
| 9 | ADA/USD | 46.955 | 0.144548 | +0.62% | 0.45x |
| 10 | AVAX/USD | 44.949 | 6.424 | +0.63% | 1.51x |
| 11 | PEPE/USD | 44.305 | 3.495e-06 | +0.81% | 5.05x |
| 12 | AAVE/USD | 42.712 | 93 | +0.39% | 0.34x |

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

- Persisted scans: 2471; predictions: 21994; observations: 1497258.
- Matured sampled outcomes across 1/6/24/48h: 57060; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46470118976 · **Generation:** 2471 · **Legacy run:** 46470118976
**Main quote time:** 2026-11-30T17:15:14.635424+00:00 · **Legacy report time:** 2026-11-30T17:16:08.411409+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7396 | 87.36 | +2.50% | 2.46x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0582055 | 78.74 | +0.63% | 4.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | 2Z/USD ⭐ | 0.01752 | 70.47 | +1.27% | 1.47x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 4 | ZEC/USD | 777.94 | 69.30 | +0.27% | 0.08x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.9923 | 63.39 | +0.87% | 0.85x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 6 | PEPE/USD | 3.495e-06 | 63.34 | +0.81% | 5.05x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | SKY/USD | 0.04932 | 57.70 | +0.00% | 0.09x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 8 | AVAX/USD | 6.424 | 53.18 | +0.63% | 1.51x | STRONG 72/100 | HIGH 55/100 | Watch |
| 9 | DOT/USD | 0.6456 | 51.42 | +0.65% | 0.95x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 10 | ADA/USD | 0.144548 | 44.57 | +0.62% | 0.45x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | BEAM/USD | 0.003299 | 40.22 | -1.49% | 0.11x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 12 | AAVE/USD | 93 | 38.01 | +0.39% | 0.34x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.74 | 86.21 | +2.50% | 2.46x | 3856 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | CAP/USD | 0.09454 | 78.40 | +1.38% | 3.80x | 5570 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | FUN/USD | 0.01177 | 75.80 | +0.95% | 1.36x | 5204 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 4 | XNY/USD | 0.004778 | 72.52 | +0.10% | 2.43x | 2155 | MODERATE 66/100 | EXTREME 89/100 | Do nothing |
| 5 | ME/USD | 0.0339 | 71.63 | +0.51% | 1.26x | 2439 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 6 | 2Z/USD ⭐ | 0.01752 | 69.80 | +1.27% | 1.47x | 1833 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 7 | XDG/USD ⭐ | 0.058348 | 68.66 | +0.63% | 4.42x | 7281 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, XDG/USD, 2Z/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
