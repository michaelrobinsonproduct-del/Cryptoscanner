# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T16:18:42.789116+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46282884191
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 519ba2c0618853e1c851ac7a7edf3bce4a99f29c (atomic ledger/results publication)
**Ledger generation:** 2324 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.88 | 75.669 | 77.567 | +3.44% | -0.11% | 0.86x | 3.1 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 2 | FUN/USD | 0.01104 | 75.611 | 71.909 | +9.20% | -0.63% | 1.69x | 9.1 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ZRO/USD | 1.109 | 71.126 | 63.181 | +4.62% | +0.00% | 1.79x | 9.0 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 4 | SOL/USD | 71.98 | 67.475 | 69.203 | +2.13% | -0.18% | 0.92x | 1.4 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.839 | 66.466 | 67.597 | +11.20% | -0.14% | 0.96x | 21.2 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.05437 | 65.799 | 74.054 | +3.25% | -0.11% | 0.23x | 7.4 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 740.81 | 64.163 | 74.046 | +3.00% | -0.51% | 0.27x | 3.9 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 59869.1 | 61.794 | 61.433 | +0.92% | -0.16% | 1.11x | 0.0 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.9443 | 60.503 | 58.711 | +0.54% | +0.01% | 1.17x | 0.1 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.481e-06 | 60.475 | 64.766 | +3.11% | -0.26% | 0.70x | 5.7 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1656 | 55.051 | 59.197 | +0.60% | -0.21% | 0.69x | 0.1 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LTC/USD | 44.24 | 54.304 | 55.856 | +1.07% | -0.09% | 0.89x | 2.3 | 2026-11-29T16:18:36.193893+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 77.567 | 64.88 | -0.11% | 0.86x |
| 2 | NIGHT/USD | 74.054 | 0.05437 | -0.11% | 0.23x |
| 3 | ZEC/USD | 74.046 | 740.81 | -0.51% | 0.27x |
| 4 | FUN/USD | 71.909 | 0.01104 | -0.63% | 1.69x |
| 5 | SOL/USD | 69.203 | 71.98 | -0.18% | 0.92x |
| 6 | LIGHTER/USD | 67.597 | 2.839 | -0.14% | 0.96x |
| 7 | PEPE/USD | 64.766 | 3.481e-06 | -0.26% | 0.70x |
| 8 | ZRO/USD | 63.181 | 1.109 | +0.00% | 1.79x |
| 9 | XBT/USD | 61.433 | 59869.1 | -0.16% | 1.11x |
| 10 | ETH/USD | 59.197 | 1656 | -0.21% | 0.69x |
| 11 | XRP/USD | 58.711 | 0.9443 | +0.01% | 1.17x |
| 12 | LTC/USD | 55.856 | 44.24 | -0.09% | 0.89x |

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

- Persisted scans: 2324; predictions: 20301; observations: 1407730.
- Matured sampled outcomes across 1/6/24/48h: 51469; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46282884191 · **Generation:** 2324 · **Legacy run:** 46282884191
**Main quote time:** 2026-11-29T16:18:42.789116+00:00 · **Legacy report time:** 2026-11-29T16:19:32.195244+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.88 | 75.67 | -0.11% | 0.86x | WEAK 43/100 | HIGH 68/100 | Watch |
| 2 | FUN/USD | 0.01104 | 75.61 | -0.63% | 1.69x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZRO/USD | 1.109 | 71.13 | +0.00% | 1.79x | STRONG 71/100 | HIGH 60/100 | Watch |
| 4 | SOL/USD | 71.98 | 67.47 | -0.18% | 0.92x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | LIGHTER/USD | 2.839 | 66.47 | -0.14% | 0.96x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 6 | NIGHT/USD | 0.05437 | 65.80 | -0.11% | 0.23x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 740.81 | 64.16 | -0.51% | 0.27x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 59869.1 | 61.79 | -0.16% | 1.11x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.9443 | 60.50 | +0.01% | 1.17x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | PEPE/USD | 3.481e-06 | 60.47 | -0.26% | 0.70x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1656 | 55.05 | -0.21% | 0.69x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LTC/USD | 44.24 | 54.30 | -0.09% | 0.89x | WEAK 32/100 | HIGH 68/100 | Do nothing |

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
