# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T06:15:05.917630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49075211961
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1df4a93c8df8558f47e7846916167d288b2b000e (atomic ledger/results publication)
**Ledger generation:** 3977 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.61 | 96.654 | 81.573 | +3.91% | +0.02% | 3.67x | 1.6 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79056 | 80.953 | 66.419 | +1.72% | +0.04% | 2.43x | 1.3 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.00246 | 79.866 | 62.210 | +4.50% | +0.53% | 3.30x | 8.2 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 23.675 | 76.178 | 79.641 | +6.32% | +0.25% | 0.53x | 4.2 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 58.04 | 75.582 | 65.787 | +1.66% | +0.02% | 1.97x | 1.7 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 4.037 | 72.960 | 82.919 | +6.62% | -0.35% | 0.18x | 6.9 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 730.97 | 70.620 | 69.253 | +2.38% | -0.00% | 1.14x | 4.8 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1489.36 | 66.802 | 70.263 | +2.19% | +0.17% | 0.57x | 0.1 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5528 | 64.131 | 49.311 | +2.73% | -0.04% | 3.34x | 3.6 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XBT/USD | 48502.9 | 63.081 | 68.227 | +1.89% | +0.19% | 0.39x | 0.0 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.5285 | 62.289 | 68.081 | +2.24% | -0.13% | 0.48x | 5.1 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LTC/USD | 40.28 | 59.251 | 61.490 | +1.10% | +0.27% | 0.64x | 2.5 | 2026-12-13T06:14:59.956211+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 82.919 | 4.037 | -0.35% | 0.18x |
| 2 | HYPE/USD | 81.573 | 61.61 | +0.02% | 3.67x |
| 3 | VVV/USD | 79.641 | 23.675 | +0.25% | 0.53x |
| 4 | ETH/USD | 70.263 | 1489.36 | +0.17% | 0.57x |
| 5 | ZEC/USD | 69.253 | 730.97 | -0.00% | 1.14x |
| 6 | XBT/USD | 68.227 | 48502.9 | +0.19% | 0.39x |
| 7 | NEAR/USD | 68.081 | 2.5285 | -0.13% | 0.48x |
| 8 | XRP/USD | 66.419 | 0.79056 | +0.04% | 2.43x |
| 9 | SOL/USD | 65.787 | 58.04 | +0.02% | 1.97x |
| 10 | PUMP/USD | 62.210 | 0.00246 | +0.53% | 3.30x |
| 11 | LTC/USD | 61.490 | 40.28 | +0.27% | 0.64x |
| 12 | DOT/USD | 49.311 | 0.5528 | -0.04% | 3.34x |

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

- Persisted scans: 3977; predictions: 37952; observations: 2406510.
- Matured sampled outcomes across 1/6/24/48h: 110947; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 904 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49075211961 · **Generation:** 3977 · **Legacy run:** 49075211961
**Main quote time:** 2026-12-13T06:15:05.917630+00:00 · **Legacy report time:** 2026-12-13T06:15:39.313429+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.61 | 96.65 | +0.02% | 3.67x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD | 0.79056 | 80.95 | +0.04% | 2.43x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD | 0.00246 | 79.87 | +0.53% | 3.30x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 4 | VVV/USD | 23.675 | 76.18 | +0.25% | 0.53x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 58.04 | 75.58 | +0.02% | 1.97x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 4.037 | 72.96 | -0.35% | 0.18x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 730.97 | 70.62 | -0.00% | 1.14x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1489.36 | 66.80 | +0.17% | 0.57x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | DOT/USD | 0.5528 | 64.13 | -0.04% | 3.34x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 10 | XBT/USD | 48502.9 | 63.08 | +0.19% | 0.39x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.5285 | 62.29 | -0.13% | 0.48x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | LTC/USD | 40.28 | 59.25 | +0.27% | 0.64x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD | 0.02317 | 87.47 | +1.89% | 7.74x | 3508 | STRONG 94/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
