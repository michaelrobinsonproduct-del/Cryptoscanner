# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T09:56:11.605450+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52090521540
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 688a08543f016d4e561f1e2b6ca45adff46b888d (atomic ledger/results publication)
**Ledger generation:** 5561 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49661.1 | 62.890 | 60.144 | +0.74% | -0.11% | 1.33x | 0.0 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1593.57 | 57.302 | 61.069 | +0.98% | -0.03% | 0.64x | 1.6 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 807.55 | 55.915 | 56.858 | +0.49% | -0.10% | 0.95x | 3.1 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | LTC/USD | 42.38 | 55.720 | 45.274 | +0.47% | +0.09% | 2.00x | 4.7 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 5 | UNI/USD | 4.6955 | 54.849 | 60.696 | +3.33% | -0.03% | 0.43x | 6.6 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.87792 | 54.785 | 41.832 | +0.79% | +0.11% | 2.24x | 1.1 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 60.34 | 53.289 | 59.078 | +0.70% | -0.05% | 0.45x | 1.7 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | AVAX/USD | 5.773 | 49.810 | 35.675 | +0.31% | -0.17% | 2.67x | 3.5 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03914 | 49.458 | 52.069 | +2.09% | -0.10% | 0.79x | 5.1 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.11622 | 49.238 | 44.249 | +0.63% | -0.03% | 1.51x | 1.9 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BNB/USD | 469.29 | 48.977 | 35.529 | +0.57% | +0.01% | 2.34x | 2.3 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.6937 | 46.722 | 47.078 | +0.67% | +0.04% | 0.95x | 1.3 | 2026-12-27T09:56:02.972935+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 61.069 | 1593.57 | -0.03% | 0.64x |
| 2 | UNI/USD | 60.696 | 4.6955 | -0.03% | 0.43x |
| 3 | XBT/USD | 60.144 | 49661.1 | -0.11% | 1.33x |
| 4 | SOL/USD | 59.078 | 60.34 | -0.05% | 0.45x |
| 5 | ZEC/USD | 56.858 | 807.55 | -0.10% | 0.95x |
| 6 | NIGHT/USD | 52.069 | 0.03914 | -0.10% | 0.79x |
| 7 | DGAI/USD | 47.078 | 0.6937 | +0.04% | 0.95x |
| 8 | LTC/USD | 45.274 | 42.38 | +0.09% | 2.00x |
| 9 | XLM/USD | 44.249 | 0.11622 | -0.03% | 1.51x |
| 10 | LINK/USD | 41.832 | 7.87792 | +0.11% | 2.24x |
| 11 | AVAX/USD | 35.675 | 5.773 | -0.17% | 2.67x |
| 12 | BNB/USD | 35.529 | 469.29 | +0.01% | 2.34x |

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

- Persisted scans: 5561; predictions: 53608; observations: 3358139.
- Matured sampled outcomes across 1/6/24/48h: 162481; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52090521540 · **Generation:** 5561 · **Legacy run:** 52090521540
**Main quote time:** 2026-12-27T09:56:11.605450+00:00 · **Legacy report time:** 2026-12-27T09:56:39.523419+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49661.1 | 62.89 | -0.11% | 1.33x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1593.57 | 57.30 | -0.03% | 0.64x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | ZEC/USD | 807.55 | 55.91 | -0.10% | 0.95x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | LTC/USD ⭐ | 42.38 | 55.72 | +0.09% | 2.00x | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 4.6955 | 54.85 | -0.03% | 0.43x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | LINK/USD | 7.87792 | 54.79 | +0.11% | 2.24x | STRONG 72/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 60.34 | 53.29 | -0.05% | 0.45x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | AVAX/USD | 5.773 | 49.81 | -0.17% | 2.67x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | NIGHT/USD | 0.03914 | 49.46 | -0.10% | 0.79x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | XLM/USD | 0.11622 | 49.24 | -0.03% | 1.51x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | BNB/USD | 469.29 | 48.98 | +0.01% | 2.34x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | DGAI/USD | 0.6937 | 46.72 | +0.04% | 0.95x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD | 0.011253 | 65.23 | +3.15% | 1.24x | 903 | MODERATE 53/100 | EXTREME 96/100 | Do nothing |
| 2 | LTC/USD ⭐ | 42.37 | 50.54 | +0.09% | 2.00x | 9012 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
