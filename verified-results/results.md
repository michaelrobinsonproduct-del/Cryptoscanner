# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T21:38:47.515430+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52390372970
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4e5139ca6eb4e0fadd78571a4f190a1d6c3b7eff (atomic ledger/results publication)
**Ledger generation:** 5714 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LAPTOP/USD | 0.01076 | 102.906 | 63.446 | +6.01% | +5.77% | 2.45x | 18.6 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10529 | 77.697 | 60.408 | +3.01% | +0.46% | 2.94x | 4.8 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00933 | 76.266 | 77.712 | +6.26% | +0.43% | 0.64x | 10.7 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7519 | 65.974 | 49.028 | +2.73% | +0.59% | 2.40x | 5.3 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ZEC/USD | 805.44 | 59.593 | 61.762 | +1.30% | -0.53% | 1.05x | 4.7 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003479 | 56.533 | 62.096 | +3.97% | -0.20% | 0.54x | 25.9 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.0399 | 54.726 | 54.159 | +1.84% | +0.35% | 0.88x | 2.5 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.3713 | 49.797 | 49.120 | +2.02% | -0.28% | 1.21x | 2.2 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.71743 | 32.607 | 30.741 | +0.63% | +0.09% | 1.14x | 34.3 | 2026-12-28T21:38:42.412092+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.712 | 0.00933 | +0.43% | 0.64x |
| 2 | LAPTOP/USD | 63.446 | 0.01076 | +5.77% | 2.45x |
| 3 | PUMP/USD | 62.096 | 0.003479 | -0.20% | 0.54x |
| 4 | ZEC/USD | 61.762 | 805.44 | -0.53% | 1.05x |
| 5 | ALGO/USD | 60.408 | 0.10529 | +0.46% | 2.94x |
| 6 | NIGHT/USD | 54.159 | 0.0399 | +0.35% | 0.88x |
| 7 | PEARL/USD | 49.120 | 1.3713 | -0.28% | 1.21x |
| 8 | TRUMP/USD | 49.028 | 0.7519 | +0.59% | 2.40x |
| 9 | DGAI/USD | 30.741 | 0.71743 | +0.09% | 1.14x |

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

- Persisted scans: 5714; predictions: 54748; observations: 3450598.
- Matured sampled outcomes across 1/6/24/48h: 167168; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52390372970 · **Generation:** 5714 · **Legacy run:** 52390372970
**Main quote time:** 2026-12-28T21:38:47.515430+00:00 · **Legacy report time:** 2026-12-28T21:39:24.616276+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LAPTOP/USD ⭐ | 0.01076 | 102.91 | +5.77% | 2.45x | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10529 | 77.70 | +0.46% | 2.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00933 | 76.27 | +0.43% | 0.64x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.7519 | 65.97 | +0.59% | 2.40x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 5 | ZEC/USD | 805.44 | 59.59 | -0.53% | 1.05x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | PUMP/USD | 0.003479 | 56.53 | -0.20% | 0.54x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 7 | NIGHT/USD | 0.0399 | 54.73 | +0.35% | 0.88x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | PEARL/USD | 1.3713 | 49.80 | -0.28% | 1.21x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 9 | DGAI/USD | 0.71743 | 32.61 | +0.09% | 1.14x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LAPTOP/USD ⭐ | 0.01077 | 84.19 | +5.77% | 2.45x | 12432 | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10529 | 83.57 | +0.46% | 2.94x | 6046 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.7521 | 61.16 | +0.59% | 2.40x | 1774 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** LAPTOP/USD, ALGO/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
