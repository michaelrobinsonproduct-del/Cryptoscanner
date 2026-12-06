# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T04:15:52.829274+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47606805192
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6f0230a55127a1f9517859fb8d8fef0ca0a5f516 (atomic ledger/results publication)
**Ledger generation:** 3197 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1389.62 | 78.945 | 86.893 | +4.65% | -0.10% | 0.26x | 1.3 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XMR/USD | 257.35 | 77.130 | 78.298 | +3.97% | +0.22% | 0.77x | 8.9 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.02 | 75.043 | 80.655 | +3.90% | +0.03% | 0.42x | 3.3 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRX/USD | 0.257143 | 73.010 | 58.441 | +0.95% | -0.09% | 26.91x | 4.7 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 58.91 | 72.616 | 82.515 | +4.17% | -0.49% | 0.26x | 3.4 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | BNB/USD | 438.95 | 72.021 | 73.767 | +3.34% | +0.04% | 0.81x | 2.3 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 44093.4 | 64.995 | 72.324 | +2.48% | -0.08% | 0.31x | 0.0 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | DRV/USD | 0.34741 | 63.208 | 72.590 | +5.41% | -0.13% | 0.12x | 6.9 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | PEAQ/USD | 0.02006 | 61.158 | 67.523 | +6.31% | +0.50% | 0.11x | 15.0 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0453176 | 60.827 | 67.887 | +1.86% | +0.09% | 0.25x | 0.2 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 32.93 | 57.966 | 66.943 | +2.14% | -0.33% | 0.27x | 6.1 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TAO/USD | 147.3605 | 57.921 | 67.284 | +2.24% | -0.14% | 0.13x | 6.8 | 2026-12-06T04:15:44.792504+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 86.893 | 1389.62 | -0.10% | 0.26x |
| 2 | SOL/USD | 82.515 | 58.91 | -0.49% | 0.26x |
| 3 | HYPE/USD | 80.655 | 61.02 | +0.03% | 0.42x |
| 4 | XMR/USD | 78.298 | 257.35 | +0.22% | 0.77x |
| 5 | BNB/USD | 73.767 | 438.95 | +0.04% | 0.81x |
| 6 | DRV/USD | 72.590 | 0.34741 | -0.13% | 0.12x |
| 7 | XBT/USD | 72.324 | 44093.4 | -0.08% | 0.31x |
| 8 | XDG/USD | 67.887 | 0.0453176 | +0.09% | 0.25x |
| 9 | PEAQ/USD | 67.523 | 0.02006 | +0.50% | 0.11x |
| 10 | TAO/USD | 67.284 | 147.3605 | -0.14% | 0.13x |
| 11 | LTC/USD | 66.943 | 32.93 | -0.33% | 0.27x |
| 12 | TRX/USD | 58.441 | 0.257143 | -0.09% | 26.91x |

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

- Persisted scans: 3197; predictions: 29325; observations: 1938925.
- Matured sampled outcomes across 1/6/24/48h: 82008; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 478 (sampled only; not a success-rate estimate).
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

**Writer:** 47606805192 · **Generation:** 3197 · **Legacy run:** 47606805192
**Main quote time:** 2026-12-06T04:15:52.829274+00:00 · **Legacy report time:** 2026-12-06T04:16:22.145509+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1389.62 | 78.95 | -0.10% | 0.26x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 2 | XMR/USD | 257.35 | 77.13 | +0.22% | 0.77x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 61.02 | 75.04 | +0.03% | 0.42x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRX/USD | 0.257143 | 73.01 | -0.09% | 26.91x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 58.91 | 72.62 | -0.49% | 0.26x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | BNB/USD | 438.95 | 72.02 | +0.04% | 0.81x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 44093.4 | 65.00 | -0.08% | 0.31x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | DRV/USD | 0.34741 | 63.21 | -0.13% | 0.12x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | PEAQ/USD | 0.02006 | 61.16 | +0.50% | 0.11x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 10 | XDG/USD | 0.0453176 | 60.83 | +0.09% | 0.25x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 32.93 | 57.97 | -0.33% | 0.27x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TAO/USD | 147.3605 | 57.92 | -0.14% | 0.13x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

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
