# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T21:27:15.132717+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50390621123
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 04cd250d755d73c1332e2c1ac778fbd6ecd0e4ed (atomic ledger/results publication)
**Ledger generation:** 4619 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 28.353 | 124.391 | 95.232 | +8.69% | +2.83% | 3.66x | 9.5 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 65.52 | 101.043 | 87.943 | +4.82% | -0.38% | 5.76x | 1.5 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.3251 | 96.047 | 82.336 | +4.27% | -0.26% | 4.64x | 5.2 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5832 | 92.305 | 84.898 | +4.52% | -0.07% | 1.77x | 3.4 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00876 | 88.132 | 88.997 | +9.91% | +0.57% | 0.63x | 11.4 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1494.13 | 84.088 | 83.592 | +4.09% | +0.16% | 0.97x | 0.1 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 661.12 | 75.989 | 58.963 | +0.74% | +0.41% | 4.88x | 2.4 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | GRASS/USD | 0.3187 | 75.199 | 73.966 | +7.38% | +0.13% | 1.06x | 9.4 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XRP/USD | 0.76564 | 74.311 | 58.776 | +0.57% | +0.11% | 4.96x | 0.4 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 10 | UNI/USD | 4.2578 | 73.427 | 81.546 | +7.15% | -0.26% | 0.32x | 6.3 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.00272 | 73.361 | 81.508 | +7.94% | +0.00% | 0.19x | 7.4 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.6889 | 72.173 | 75.933 | +3.22% | +0.07% | 0.59x | 1.7 | 2026-12-18T21:27:09.024172+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.232 | 28.353 | +2.83% | 3.66x |
| 2 | MON/USD | 88.997 | 0.00876 | +0.57% | 0.63x |
| 3 | HYPE/USD | 87.943 | 65.52 | -0.38% | 5.76x |
| 4 | SUI/USD | 84.898 | 0.5832 | -0.07% | 1.77x |
| 5 | ETH/USD | 83.592 | 1494.13 | +0.16% | 0.97x |
| 6 | NEAR/USD | 82.336 | 2.3251 | -0.26% | 4.64x |
| 7 | UNI/USD | 81.546 | 4.2578 | -0.26% | 0.32x |
| 8 | PUMP/USD | 81.508 | 0.00272 | +0.00% | 0.19x |
| 9 | LINK/USD | 75.933 | 7.6889 | +0.07% | 0.59x |
| 10 | GRASS/USD | 73.966 | 0.3187 | +0.13% | 1.06x |
| 11 | ZEC/USD | 58.963 | 661.12 | +0.41% | 4.88x |
| 12 | XRP/USD | 58.776 | 0.76564 | +0.11% | 4.96x |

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

- Persisted scans: 4619; predictions: 45292; observations: 2791377.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42419. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50390621123 · **Generation:** 4619 · **Legacy run:** 50390621123
**Main quote time:** 2026-12-18T21:27:15.132717+00:00 · **Legacy report time:** 2026-12-18T21:27:51.702911+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 28.353 | 124.39 | +2.83% | 3.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 65.52 | 101.04 | -0.38% | 5.76x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.3251 | 96.05 | -0.26% | 4.64x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.5832 | 92.31 | -0.07% | 1.77x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | MON/USD | 0.00876 | 88.13 | +0.57% | 0.63x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1494.13 | 84.09 | +0.16% | 0.97x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 661.12 | 75.99 | +0.41% | 4.88x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | GRASS/USD | 0.3187 | 75.20 | +0.13% | 1.06x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 9 | XRP/USD | 0.76564 | 74.31 | +0.11% | 4.96x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | UNI/USD | 4.2578 | 73.43 | -0.26% | 0.32x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | PUMP/USD | 0.00272 | 73.36 | +0.00% | 0.19x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.6889 | 72.17 | +0.07% | 0.59x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 28.294 | 100.00 | +2.83% | 3.66x | 10627 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.04389 | 82.31 | +0.39% | 13.20x | 3511 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
