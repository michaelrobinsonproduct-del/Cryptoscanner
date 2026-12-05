# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T15:59:58.093077+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47538903278
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1f326b8e06f205204571e6d9410bd9918de275b9 (atomic ledger/results publication)
**Ledger generation:** 3141 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TON/USD | 0.724 | 77.848 | 71.877 | +5.39% | -0.41% | 1.80x | 13.8 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ASTER/USD | 0.36998 | 69.819 | 79.547 | +8.67% | -0.63% | 0.34x | 12.2 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XLM/USD | 0.105465 | 69.076 | 63.593 | +1.66% | -0.30% | 1.70x | 6.1 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CT/USD | 0.1347 | 58.864 | 65.595 | +8.54% | -0.37% | 0.51x | 22.3 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | HBAR/USD | 0.04443 | 54.760 | 58.141 | +0.93% | -0.69% | 1.01x | 6.8 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | VVV/USD | 22.212 | 47.564 | 63.160 | +2.74% | -2.42% | 0.65x | 22.1 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 19/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | AUD/USD | 0.65796 | 46.384 | 55.282 | +0.27% | +0.03% | 0.10x | 3.2 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | MEGA/USD | 0.0352 | 46.058 | 37.098 | +2.65% | -0.56% | 2.18x | 25.6 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 43/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | USELESS/USD | 0.07022 | 38.291 | 35.839 | +2.60% | -0.84% | 1.67x | 44.2 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.8141 | 38.102 | 39.675 | +1.32% | -0.17% | 0.93x | 26.8 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.04053 | 25.999 | 36.272 | +1.32% | -1.05% | 0.50x | 17.2 | 2026-12-05T15:59:51.676158+00:00 | Not calibrated | WEAK 13/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 79.547 | 0.36998 | -0.63% | 0.34x |
| 2 | TON/USD | 71.877 | 0.724 | -0.41% | 1.80x |
| 3 | CT/USD | 65.595 | 0.1347 | -0.37% | 0.51x |
| 4 | XLM/USD | 63.593 | 0.105465 | -0.30% | 1.70x |
| 5 | VVV/USD | 63.160 | 22.212 | -2.42% | 0.65x |
| 6 | HBAR/USD | 58.141 | 0.04443 | -0.69% | 1.01x |
| 7 | AUD/USD | 55.282 | 0.65796 | +0.03% | 0.10x |
| 8 | DGAI/USD | 39.675 | 0.8141 | -0.17% | 0.93x |
| 9 | MEGA/USD | 37.098 | 0.0352 | -0.56% | 2.18x |
| 10 | SKY/USD | 36.272 | 0.04053 | -1.05% | 0.50x |
| 11 | USELESS/USD | 35.839 | 0.07022 | -0.84% | 1.67x |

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

- Persisted scans: 3141; predictions: 28662; observations: 1904933.
- Matured sampled outcomes across 1/6/24/48h: 79435; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 420 (sampled only; not a success-rate estimate).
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

**Writer:** 47538903278 · **Generation:** 3141 · **Legacy run:** 47538903278
**Main quote time:** 2026-12-05T15:59:58.093077+00:00 · **Legacy report time:** 2026-12-05T16:00:20.842896+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD | 0.724 | 77.85 | -0.41% | 1.80x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 2 | ASTER/USD | 0.36998 | 69.82 | -0.63% | 0.34x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 3 | XLM/USD | 0.105465 | 69.08 | -0.30% | 1.70x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | CT/USD | 0.1347 | 58.86 | -0.37% | 0.51x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 5 | HBAR/USD | 0.04443 | 54.76 | -0.69% | 1.01x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | VVV/USD | 22.212 | 47.56 | -2.42% | 0.65x | WEAK 19/100 | EXTREME 92/100 | Do nothing |
| 7 | AUD/USD | 0.65796 | 46.38 | +0.03% | 0.10x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 8 | MEGA/USD | 0.0352 | 46.06 | -0.56% | 2.18x | WEAK 43/100 | EXTREME 85/100 | Do nothing |
| 9 | USELESS/USD | 0.07022 | 38.29 | -0.84% | 1.67x | WEAK 24/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | DGAI/USD | 0.8141 | 38.10 | -0.17% | 0.93x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | SKY/USD | 0.04053 | 26.00 | -1.05% | 0.50x | WEAK 13/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11878 | 92.32 | +2.24% | 1.15x | 39986 | STRONG 76/100 | HIGH 68/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
