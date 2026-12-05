# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T11:10:32.808300+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47512580058
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7ce2632994d14bf265c7171c409c946b2aa6a3a3 (atomic ledger/results publication)
**Ledger generation:** 3118 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.719 | 86.423 | 89.516 | +5.09% | +0.75% | 0.32x | 2.2 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ASTER/USD | 0.36482 | 79.727 | 77.930 | +7.16% | -0.03% | 1.19x | 13.7 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | BILL/USD | 0.003414 | 72.069 | 70.367 | +7.36% | +0.18% | 1.08x | 14.6 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | TON/USD | 0.725 | 65.036 | 71.513 | +5.53% | -0.14% | 0.42x | 13.8 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7284 | 57.908 | 64.974 | +5.69% | -0.46% | 0.53x | 24.7 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.105479 | 57.828 | 63.928 | +1.67% | -0.53% | 0.66x | 5.6 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | BNB/USD | 433.9 | 57.263 | 59.868 | +0.98% | +0.33% | 0.57x | 3.9 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 145.4848 | 57.075 | 59.792 | +1.54% | +0.50% | 0.48x | 11.9 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74045 | 55.445 | 59.131 | +0.70% | -0.76% | 1.01x | 1.5 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | UNI/USD | 3.7702 | 52.744 | 61.650 | +1.38% | -0.62% | 0.42x | 6.1 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0864 | 51.214 | 60.722 | +1.65% | -0.58% | 0.34x | 11.6 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | PUMP/USD | 0.002216 | 44.941 | 51.556 | +0.64% | -0.05% | 0.36x | 13.6 | 2026-12-05T11:10:24.314798+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.516 | 22.719 | +0.75% | 0.32x |
| 2 | ASTER/USD | 77.930 | 0.36482 | -0.03% | 1.19x |
| 3 | TON/USD | 71.513 | 0.725 | -0.14% | 0.42x |
| 4 | BILL/USD | 70.367 | 0.003414 | +0.18% | 1.08x |
| 5 | TRUMP/USD | 64.974 | 0.7284 | -0.46% | 0.53x |
| 6 | XLM/USD | 63.928 | 0.105479 | -0.53% | 0.66x |
| 7 | UNI/USD | 61.650 | 3.7702 | -0.62% | 0.42x |
| 8 | ENA/USD | 60.722 | 0.0864 | -0.58% | 0.34x |
| 9 | BNB/USD | 59.868 | 433.9 | +0.33% | 0.57x |
| 10 | TAO/USD | 59.792 | 145.4848 | +0.50% | 0.48x |
| 11 | XRP/USD | 59.131 | 0.74045 | -0.76% | 1.01x |
| 12 | PUMP/USD | 51.556 | 0.002216 | -0.05% | 0.36x |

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

- Persisted scans: 3118; predictions: 28415; observations: 1890972.
- Matured sampled outcomes across 1/6/24/48h: 78461; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47512580058 · **Generation:** 3118 · **Legacy run:** 47512580058
**Main quote time:** 2026-12-05T11:10:32.808300+00:00 · **Legacy report time:** 2026-12-05T11:11:07.936103+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.719 | 86.42 | +0.75% | 0.32x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 2 | ASTER/USD | 0.36482 | 79.73 | -0.03% | 1.19x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 3 | BILL/USD ⭐ | 0.003414 | 72.07 | +0.18% | 1.08x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 4 | TON/USD | 0.725 | 65.04 | -0.14% | 0.42x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | TRUMP/USD | 0.7284 | 57.91 | -0.46% | 0.53x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 6 | XLM/USD | 0.105479 | 57.83 | -0.53% | 0.66x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | BNB/USD | 433.9 | 57.26 | +0.33% | 0.57x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 145.4848 | 57.07 | +0.50% | 0.48x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.74045 | 55.44 | -0.76% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | UNI/USD | 3.7702 | 52.74 | -0.62% | 0.42x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ENA/USD | 0.0864 | 51.21 | -0.58% | 0.34x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | PUMP/USD | 0.002216 | 44.94 | -0.05% | 0.36x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.003415 | 72.48 | +0.18% | 1.08x | 3734 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
