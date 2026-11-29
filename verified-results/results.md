# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T22:14:10.560479+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46316188576
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5a9db1e7afb84f41f4acd0692635ffea4bbd53f4 (atomic ledger/results publication)
**Ledger generation:** 2360 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05442 | 90.986 | 76.556 | +3.34% | +0.35% | 2.27x | 3.7 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 63.63 | 63.113 | 63.585 | +1.45% | -0.11% | 1.01x | 3.1 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1142 | 60.120 | 67.715 | +7.33% | -0.44% | 0.46x | 17.5 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | LINK/USD | 9.06503 | 59.060 | 45.515 | +0.28% | -0.29% | 3.09x | 2.9 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZRO/USD | 1.114 | 57.424 | 63.451 | +5.09% | +0.09% | 0.35x | 18.0 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ZEC/USD | 724.32 | 54.204 | 57.744 | +0.71% | -0.45% | 0.87x | 4.4 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DCR/USD | 10.365 | 48.883 | 35.851 | +0.92% | -0.39% | 3.61x | 2.9 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TAO/USD | 182.5412 | 47.098 | 53.323 | +0.40% | -0.21% | 0.48x | 9.0 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.398e-06 | 41.782 | 47.830 | +0.65% | -0.18% | 0.48x | 2.9 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | W/USD | 0.00874 | 24.814 | 30.395 | +0.69% | -0.23% | 0.56x | 11.4 | 2026-11-29T22:14:01.992716+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 76.556 | 0.05442 | +0.35% | 2.27x |
| 2 | PONS/USD | 67.715 | 0.1142 | -0.44% | 0.46x |
| 3 | HYPE/USD | 63.585 | 63.63 | -0.11% | 1.01x |
| 4 | ZRO/USD | 63.451 | 1.114 | +0.09% | 0.35x |
| 5 | ZEC/USD | 57.744 | 724.32 | -0.45% | 0.87x |
| 6 | TAO/USD | 53.323 | 182.5412 | -0.21% | 0.48x |
| 7 | PEPE/USD | 47.830 | 3.398e-06 | -0.18% | 0.48x |
| 8 | LINK/USD | 45.515 | 9.06503 | -0.29% | 3.09x |
| 9 | DCR/USD | 35.851 | 10.365 | -0.39% | 3.61x |
| 10 | W/USD | 30.395 | 0.00874 | -0.23% | 0.56x |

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

- Persisted scans: 2360; predictions: 20731; observations: 1429654.
- Matured sampled outcomes across 1/6/24/48h: 52796; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 173 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46316188576 · **Generation:** 2360 · **Legacy run:** 46316188576
**Main quote time:** 2026-11-29T22:14:10.560479+00:00 · **Legacy report time:** 2026-11-29T22:15:04.366445+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05442 | 90.99 | +0.35% | 2.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 63.63 | 63.11 | -0.11% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |
| 3 | PONS/USD | 0.1142 | 60.12 | -0.44% | 0.46x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 4 | LINK/USD | 9.06503 | 59.06 | -0.29% | 3.09x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | ZRO/USD | 1.114 | 57.42 | +0.09% | 0.35x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | ZEC/USD | 724.32 | 54.20 | -0.45% | 0.87x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | DCR/USD | 10.365 | 48.88 | -0.39% | 3.61x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 8 | TAO/USD | 182.5412 | 47.10 | -0.21% | 0.48x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEPE/USD | 3.398e-06 | 41.78 | -0.18% | 0.48x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | W/USD | 0.00874 | 24.81 | -0.23% | 0.56x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05433 | 88.81 | +0.35% | 2.27x | 21687 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GBP/USD | 1.3104 | 61.48 | +0.12% | 14.52x | 18847 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
