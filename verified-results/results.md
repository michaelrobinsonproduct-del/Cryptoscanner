# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T12:30:45.003521+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51584420458
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 18ff4ecd956df1b9d2fe147170b51a6fec9826a7 (atomic ledger/results publication)
**Ledger generation:** 5272 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.183 | 102.518 | 89.870 | +5.50% | +0.01% | 2.26x | 7.3 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.529 | 88.429 | 66.353 | +9.62% | +1.49% | 2.46x | 27.7 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ZEC/USD | 751.01 | 87.428 | 92.234 | +5.52% | -0.24% | 0.64x | 2.8 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1341 | 86.734 | 91.443 | +6.43% | +0.83% | 0.12x | 7.5 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002993 | 80.095 | 84.023 | +7.20% | -0.53% | 0.87x | 10.0 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ETH/USD | 1563.22 | 78.651 | 72.723 | +2.54% | +0.09% | 1.55x | 0.1 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2534 | 78.543 | 64.606 | +1.82% | -0.21% | 2.88x | 6.2 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | INJ/USD | 5.294 | 77.963 | 72.634 | +5.96% | -0.19% | 1.63x | 7.6 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 9 | STRK/USD | 0.06026 | 75.627 | 77.348 | +9.48% | +0.75% | 0.45x | 15.0 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 48319.4 | 72.871 | 74.570 | +2.80% | +0.20% | 0.73x | 0.0 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78739 | 69.650 | 66.671 | +1.69% | -0.33% | 1.46x | 0.4 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SOL/USD | 60.51 | 66.806 | 69.321 | +2.28% | -0.07% | 0.78x | 3.3 | 2026-12-24T12:30:39.048106+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 92.234 | 751.01 | -0.24% | 0.64x |
| 2 | ENA/USD | 91.443 | 0.1341 | +0.83% | 0.12x |
| 3 | VVV/USD | 89.870 | 34.183 | +0.01% | 2.26x |
| 4 | PUMP/USD | 84.023 | 0.002993 | -0.53% | 0.87x |
| 5 | STRK/USD | 77.348 | 0.06026 | +0.75% | 0.45x |
| 6 | XBT/USD | 74.570 | 48319.4 | +0.20% | 0.73x |
| 7 | ETH/USD | 72.723 | 1563.22 | +0.09% | 1.55x |
| 8 | INJ/USD | 72.634 | 5.294 | -0.19% | 1.63x |
| 9 | SOL/USD | 69.321 | 60.51 | -0.07% | 0.78x |
| 10 | XRP/USD | 66.671 | 0.78739 | -0.33% | 1.46x |
| 11 | LIGHTER/USD | 66.353 | 2.529 | +1.49% | 2.46x |
| 12 | NEAR/USD | 64.606 | 2.2534 | -0.21% | 2.88x |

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

- Persisted scans: 5272; predictions: 51006; observations: 3183829.
- Matured sampled outcomes across 1/6/24/48h: 150788; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1107 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51584420458 · **Generation:** 5272 · **Legacy run:** 51584420458
**Main quote time:** 2026-12-24T12:30:45.003521+00:00 · **Legacy report time:** 2026-12-24T12:31:46.005470+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.183 | 102.52 | +0.01% | 2.26x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.529 | 88.43 | +1.49% | 2.46x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD | 751.01 | 87.43 | -0.24% | 0.64x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | ENA/USD | 0.1341 | 86.73 | +0.83% | 0.12x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | PUMP/USD | 0.002993 | 80.09 | -0.53% | 0.87x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 6 | ETH/USD ⭐ | 1563.22 | 78.65 | +0.09% | 1.55x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2534 | 78.54 | -0.21% | 2.88x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | INJ/USD | 5.294 | 77.96 | -0.19% | 1.63x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 9 | STRK/USD | 0.06026 | 75.63 | +0.75% | 0.45x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 48319.4 | 72.87 | +0.20% | 0.73x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.78739 | 69.65 | -0.33% | 1.46x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | SOL/USD | 60.51 | 66.81 | -0.07% | 0.78x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1564.23 | 85.56 | +0.09% | 1.55x | 46039 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.529 | 83.45 | +1.49% | 2.46x | 3041 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** LIGHTER/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
