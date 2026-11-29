# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T21:48:57.913773+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46313831301
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 16a5522dca73e9477398dbbd41ce68bebbe5ec6e (atomic ledger/results publication)
**Ledger generation:** 2357 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05456 | 90.312 | 78.425 | +3.61% | -0.27% | 2.33x | 3.7 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.04 | 80.220 | 68.951 | +2.10% | -0.75% | 9.75x | 1.6 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1153 | 75.013 | 72.123 | +8.36% | -1.97% | 2.27x | 8.7 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | ZRO/USD | 1.118 | 71.119 | 66.088 | +5.47% | -0.71% | 1.86x | 17.9 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DRV/USD | 0.36759 | 64.427 | 69.095 | +6.28% | -1.79% | 1.43x | 16.9 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TAO/USD | 183.034 | 54.678 | 55.980 | +0.68% | -0.69% | 1.22x | 7.4 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 729.8 | 53.530 | 63.368 | +1.47% | -1.13% | 0.58x | 3.8 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | VELO/USD | 0.002451 | 52.967 | 43.264 | +2.08% | -0.96% | 2.45x | 4.1 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | BCH/USD | 211.97 | 52.082 | 42.425 | +0.26% | -1.07% | 4.12x | 3.3 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.412e-06 | 50.565 | 50.593 | +1.07% | -0.67% | 1.33x | 2.9 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002608 | 48.362 | 53.094 | +2.72% | -1.03% | 1.04x | 3.8 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 12 | DCR/USD | 10.412 | 45.265 | 39.443 | +1.37% | -0.34% | 1.75x | 1.9 | 2026-11-29T21:48:49.186164+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.425 | 0.05456 | -0.27% | 2.33x |
| 2 | PONS/USD | 72.123 | 0.1153 | -1.97% | 2.27x |
| 3 | DRV/USD | 69.095 | 0.36759 | -1.79% | 1.43x |
| 4 | HYPE/USD | 68.951 | 64.04 | -0.75% | 9.75x |
| 5 | ZRO/USD | 66.088 | 1.118 | -0.71% | 1.86x |
| 6 | ZEC/USD | 63.368 | 729.8 | -1.13% | 0.58x |
| 7 | TAO/USD | 55.980 | 183.034 | -0.69% | 1.22x |
| 8 | PUMP/USD | 53.094 | 0.002608 | -1.03% | 1.04x |
| 9 | PEPE/USD | 50.593 | 3.412e-06 | -0.67% | 1.33x |
| 10 | VELO/USD | 43.264 | 0.002451 | -0.96% | 2.45x |
| 11 | BCH/USD | 42.425 | 211.97 | -1.07% | 4.12x |
| 12 | DCR/USD | 39.443 | 10.412 | -0.34% | 1.75x |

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

- Persisted scans: 2357; predictions: 20697; observations: 1427827.
- Matured sampled outcomes across 1/6/24/48h: 52686; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46313831301 · **Generation:** 2357 · **Legacy run:** 46313831301
**Main quote time:** 2026-11-29T21:48:57.913773+00:00 · **Legacy report time:** 2026-11-29T21:49:49.099402+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05456 | 90.31 | -0.27% | 2.33x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 64.04 | 80.22 | -0.75% | 9.75x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | PONS/USD | 0.1153 | 75.01 | -1.97% | 2.27x | MODERATE 68/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | ZRO/USD | 1.118 | 71.12 | -0.71% | 1.86x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 5 | DRV/USD | 0.36759 | 64.43 | -1.79% | 1.43x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TAO/USD | 183.034 | 54.68 | -0.69% | 1.22x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 729.8 | 53.53 | -1.13% | 0.58x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | VELO/USD | 0.002451 | 52.97 | -0.96% | 2.45x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 9 | BCH/USD | 211.97 | 52.08 | -1.07% | 4.12x | MODERATE 56/100 | HIGH 65/100 | Watch |
| 10 | PEPE/USD | 3.412e-06 | 50.56 | -0.67% | 1.33x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | PUMP/USD | 0.002608 | 48.36 | -1.03% | 1.04x | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing |
| 12 | DCR/USD | 10.412 | 45.27 | -0.34% | 1.75x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
