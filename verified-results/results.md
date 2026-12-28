# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T21:17:00.115455+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52386988563
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7594d2bdc3d5a62db9034bd8f6e2de09eabd8a8f (atomic ledger/results publication)
**Ledger generation:** 5711 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003467 | 80.219 | 58.560 | +3.62% | +1.33% | 18.68x | 26.0 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.0093 | 64.945 | 69.916 | +5.92% | +0.00% | 0.50x | 21.6 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ZEC/USD | 811.3 | 62.494 | 66.875 | +2.04% | -0.27% | 0.70x | 4.8 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10471 | 59.718 | 55.765 | +2.45% | -0.32% | 1.56x | 9.6 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.3722 | 59.637 | 46.537 | +2.09% | +0.65% | 1.99x | 8.0 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7513 | 43.634 | 48.274 | +2.65% | +0.77% | 0.15x | 5.3 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71822 | 40.279 | 37.928 | +0.74% | +0.42% | 1.03x | 21.5 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03973 | 39.600 | 41.126 | +1.40% | +0.30% | 0.70x | 22.7 | 2026-12-28T21:16:54.634070+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.916 | 0.0093 | +0.00% | 0.50x |
| 2 | ZEC/USD | 66.875 | 811.3 | -0.27% | 0.70x |
| 3 | PUMP/USD | 58.560 | 0.003467 | +1.33% | 18.68x |
| 4 | ALGO/USD | 55.765 | 0.10471 | -0.32% | 1.56x |
| 5 | TRUMP/USD | 48.274 | 0.7513 | +0.77% | 0.15x |
| 6 | PEARL/USD | 46.537 | 1.3722 | +0.65% | 1.99x |
| 7 | NIGHT/USD | 41.126 | 0.03973 | +0.30% | 0.70x |
| 8 | DGAI/USD | 37.928 | 0.71822 | +0.42% | 1.03x |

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

- Persisted scans: 5711; predictions: 54723; observations: 3448783.
- Matured sampled outcomes across 1/6/24/48h: 167118; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52386988563 · **Generation:** 5711 · **Legacy run:** 52386988563
**Main quote time:** 2026-12-28T21:17:00.115455+00:00 · **Legacy report time:** 2026-12-28T21:17:32.139232+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003467 | 80.22 | +1.33% | 18.68x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | MON/USD | 0.0093 | 64.94 | +0.00% | 0.50x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 3 | ZEC/USD | 811.3 | 62.49 | -0.27% | 0.70x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 4 | ALGO/USD | 0.10471 | 59.72 | -0.32% | 1.56x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.3722 | 59.64 | +0.65% | 1.99x | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 6 | TRUMP/USD | 0.7513 | 43.63 | +0.77% | 0.15x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.71822 | 40.28 | +0.42% | 1.03x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 8 | NIGHT/USD | 0.03973 | 39.60 | +0.30% | 0.70x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003491 | 91.90 | +1.33% | 18.68x | 6676 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.3722 | 70.06 | +0.65% | 1.99x | 12296 | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 3 | DGAI/USD ⭐ | 0.71881 | 41.36 | +0.42% | 1.03x | 42022 | MODERATE 61/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PUMP/USD, PEARL/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
