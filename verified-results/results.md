# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T22:24:01.961874+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46317146635
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 521150731172558604c3a57903b8fc94f20dce61 (atomic ledger/results publication)
**Ledger generation:** 2361 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05439 | 85.312 | 75.240 | +3.29% | -0.35% | 2.18x | 5.5 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.7 | 60.256 | 65.152 | +1.56% | -0.13% | 0.57x | 1.6 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LINK/USD | 9.07527 | 59.893 | 46.920 | +0.39% | -0.41% | 4.30x | 1.9 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 726.58 | 58.804 | 59.951 | +1.02% | -0.43% | 1.10x | 4.4 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1147 | 56.871 | 67.779 | +7.80% | -0.61% | 0.21x | 17.5 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | ZRO/USD | 1.111 | 54.573 | 66.103 | +4.81% | -0.54% | 0.11x | 9.0 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0568806 | 46.378 | 53.845 | +0.31% | -0.11% | 0.31x | 0.6 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TAO/USD | 182.9 | 46.321 | 55.943 | +0.60% | -0.19% | 0.13x | 6.5 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DCR/USD | 10.37 | 42.154 | 37.160 | +0.96% | -0.07% | 1.53x | 1.0 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.411e-06 | 41.321 | 49.139 | +1.04% | -0.23% | 0.34x | 5.9 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ICP/USD | 1.898 | 35.487 | 32.414 | +0.58% | -0.21% | 1.41x | 10.5 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | VELO/USD | 0.002431 | 23.643 | 35.378 | +1.25% | -0.98% | 0.32x | 8.2 | 2026-11-29T22:23:55.099984+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 75.240 | 0.05439 | -0.35% | 2.18x |
| 2 | PONS/USD | 67.779 | 0.1147 | -0.61% | 0.21x |
| 3 | ZRO/USD | 66.103 | 1.111 | -0.54% | 0.11x |
| 4 | HYPE/USD | 65.152 | 63.7 | -0.13% | 0.57x |
| 5 | ZEC/USD | 59.951 | 726.58 | -0.43% | 1.10x |
| 6 | TAO/USD | 55.943 | 182.9 | -0.19% | 0.13x |
| 7 | XDG/USD | 53.845 | 0.0568806 | -0.11% | 0.31x |
| 8 | PEPE/USD | 49.139 | 3.411e-06 | -0.23% | 0.34x |
| 9 | LINK/USD | 46.920 | 9.07527 | -0.41% | 4.30x |
| 10 | DCR/USD | 37.160 | 10.37 | -0.07% | 1.53x |
| 11 | VELO/USD | 35.378 | 0.002431 | -0.98% | 0.32x |
| 12 | ICP/USD | 32.414 | 1.898 | -0.21% | 1.41x |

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

- Persisted scans: 2361; predictions: 20743; observations: 1430263.
- Matured sampled outcomes across 1/6/24/48h: 52838; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46317146635 · **Generation:** 2361 · **Legacy run:** 46317146635
**Main quote time:** 2026-11-29T22:24:01.961874+00:00 · **Legacy report time:** 2026-11-29T22:24:52.695119+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05439 | 85.31 | -0.35% | 2.18x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 63.7 | 60.26 | -0.13% | 0.57x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 3 | LINK/USD | 9.07527 | 59.89 | -0.41% | 4.30x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 726.58 | 58.80 | -0.43% | 1.10x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | PONS/USD | 0.1147 | 56.87 | -0.61% | 0.21x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 6 | ZRO/USD | 1.111 | 54.57 | -0.54% | 0.11x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDG/USD | 0.0568806 | 46.38 | -0.11% | 0.31x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TAO/USD | 182.9 | 46.32 | -0.19% | 0.13x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DCR/USD | 10.37 | 42.15 | -0.07% | 1.53x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 10 | PEPE/USD | 3.411e-06 | 41.32 | -0.23% | 0.34x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ICP/USD | 1.898 | 35.49 | -0.21% | 1.41x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | VELO/USD | 0.002431 | 23.64 | -0.98% | 0.32x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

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
