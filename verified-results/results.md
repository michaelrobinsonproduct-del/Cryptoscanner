# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T02:29:04.466290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52662542853
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1cba9f98e222097d9d205fa75f64a53aff8c560b (atomic ledger/results publication)
**Ledger generation:** 5883 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06257 | 91.933 | 84.744 | +6.63% | +1.84% | 0.80x | 12.8 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TAO/USD | 179.2542 | 75.535 | 60.906 | +1.20% | +0.09% | 2.42x | 4.9 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.09335 | 75.105 | 80.296 | +4.21% | -0.74% | 0.85x | 1.1 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04199 | 69.787 | 65.655 | +2.89% | +1.06% | 0.88x | 2.4 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1547.6 | 61.921 | 59.294 | +0.74% | +0.24% | 1.14x | 1.8 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | VVV/USD | 36.481 | 61.598 | 66.701 | +2.32% | -0.38% | 0.68x | 9.1 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75227 | 59.856 | 56.943 | +0.35% | +0.09% | 1.25x | 1.1 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.15 | 58.484 | 58.231 | +0.57% | +0.22% | 0.92x | 1.5 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZEC/USD | 876.11 | 57.596 | 62.352 | +1.30% | +0.40% | 0.33x | 3.5 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.3059 | 56.704 | 60.503 | +1.16% | -0.30% | 0.77x | 5.2 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1235 | 56.048 | 36.138 | +1.31% | +0.98% | 2.65x | 8.1 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XMR/USD | 398.22 | 55.385 | 43.827 | +0.53% | -0.01% | 2.16x | 7.3 | 2026-12-30T02:28:56.104227+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 84.744 | 0.06257 | +1.84% | 0.80x |
| 2 | CC/USD | 80.296 | 0.09335 | -0.74% | 0.85x |
| 3 | VVV/USD | 66.701 | 36.481 | -0.38% | 0.68x |
| 4 | NIGHT/USD | 65.655 | 0.04199 | +1.06% | 0.88x |
| 5 | ZEC/USD | 62.352 | 876.11 | +0.40% | 0.33x |
| 6 | TAO/USD | 60.906 | 179.2542 | +0.09% | 2.42x |
| 7 | NEAR/USD | 60.503 | 2.3059 | -0.30% | 0.77x |
| 8 | ETH/USD | 59.294 | 1547.6 | +0.24% | 1.14x |
| 9 | HYPE/USD | 58.231 | 65.15 | +0.22% | 0.92x |
| 10 | XRP/USD | 56.943 | 0.75227 | +0.09% | 1.25x |
| 11 | XMR/USD | 43.827 | 398.22 | -0.01% | 2.16x |
| 12 | PONS/USD | 36.138 | 0.1235 | +0.98% | 2.65x |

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

- Persisted scans: 5883; predictions: 56630; observations: 3552795.
- Matured sampled outcomes across 1/6/24/48h: 172544; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1157 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52662542853 · **Generation:** 5883 · **Legacy run:** 52662542853
**Main quote time:** 2026-12-30T02:29:04.466290+00:00 · **Legacy report time:** 2026-12-30T02:29:42.997464+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06257 | 91.93 | +1.84% | 0.80x | STRONG 71/100 | HIGH 68/100 | Watch |
| 2 | TAO/USD ⭐ | 179.2542 | 75.54 | +0.09% | 2.42x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.09335 | 75.10 | -0.74% | 0.85x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.04199 | 69.79 | +1.06% | 0.88x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1547.6 | 61.92 | +0.24% | 1.14x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | VVV/USD | 36.481 | 61.60 | -0.38% | 0.68x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD ⭐ | 0.75227 | 59.86 | +0.09% | 1.25x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | HYPE/USD | 65.15 | 58.48 | +0.22% | 0.92x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | ZEC/USD | 876.11 | 57.60 | +0.40% | 0.33x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | NEAR/USD | 2.3059 | 56.70 | -0.30% | 0.77x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | PONS/USD | 0.1235 | 56.05 | +0.98% | 2.65x | STRONG 83/100 | HIGH 67/100 | Watch |
| 12 | XMR/USD | 398.22 | 55.38 | -0.01% | 2.16x | MODERATE 58/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 179.0549 | 59.53 | +0.09% | 2.42x | 8892 | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1546.72 | 59.32 | +0.24% | 1.14x | 36941 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD ⭐ | 0.75236 | 56.05 | +0.09% | 1.25x | 20130 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, ETH/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
