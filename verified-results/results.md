# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T21:18:20.315771+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49649035988
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 680364401557549cea889da899ab2d0deb9ecbc1 (atomic ledger/results publication)
**Ledger generation:** 4295 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09916 | 91.482 | 96.468 | +8.97% | +0.15% | 0.43x | 7.1 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.3599 | 82.965 | 73.124 | +2.80% | -0.47% | 2.22x | 3.0 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 23.035 | 81.359 | 89.637 | +7.04% | -0.20% | 0.27x | 9.6 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.57 | 76.675 | 83.878 | +4.35% | -0.03% | 0.30x | 3.1 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | STRK/USD | 0.0445 | 75.705 | 71.084 | +5.13% | +1.43% | 0.75x | 18.0 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1402.13 | 66.135 | 64.360 | +1.34% | -0.03% | 1.19x | 0.1 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75509 | 64.876 | 64.053 | +1.30% | +0.04% | 1.06x | 0.1 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | CC/USD | 0.07293 | 64.669 | 66.958 | +4.26% | +0.21% | 0.67x | 5.5 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | DRV/USD | 0.30765 | 64.533 | 69.423 | +7.91% | -0.16% | 0.59x | 15.0 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.05328 | 64.442 | 69.906 | +2.37% | -0.33% | 0.62x | 3.4 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.225 | 62.461 | 66.959 | +11.81% | -0.31% | 0.71x | 22.5 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | WEAK 26/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | CRV/USD | 0.12334 | 58.500 | 70.117 | +5.79% | -0.73% | 0.21x | 13.8 | 2026-12-15T21:18:11.613537+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.468 | 0.09916 | +0.15% | 0.43x |
| 2 | VVV/USD | 89.637 | 23.035 | -0.20% | 0.27x |
| 3 | HYPE/USD | 83.878 | 63.57 | -0.03% | 0.30x |
| 4 | NEAR/USD | 73.124 | 2.3599 | -0.47% | 2.22x |
| 5 | STRK/USD | 71.084 | 0.0445 | +1.43% | 0.75x |
| 6 | CRV/USD | 70.117 | 0.12334 | -0.73% | 0.21x |
| 7 | LINK/USD | 69.906 | 7.05328 | -0.33% | 0.62x |
| 8 | DRV/USD | 69.423 | 0.30765 | -0.16% | 0.59x |
| 9 | LIGHTER/USD | 66.959 | 2.225 | -0.31% | 0.71x |
| 10 | CC/USD | 66.958 | 0.07293 | +0.21% | 0.67x |
| 11 | ETH/USD | 64.360 | 1402.13 | -0.03% | 1.19x |
| 12 | XRP/USD | 64.053 | 0.75509 | +0.04% | 1.06x |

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

- Persisted scans: 4295; predictions: 41452; observations: 2597251.
- Matured sampled outcomes across 1/6/24/48h: 122573; gap abstentions: 38416. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49649035988 · **Generation:** 4295 · **Legacy run:** 49649035988
**Main quote time:** 2026-12-15T21:18:20.315771+00:00 · **Legacy report time:** 2026-12-15T21:18:44.754345+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09916 | 91.48 | +0.15% | 0.43x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD | 2.3599 | 82.96 | -0.47% | 2.22x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 23.035 | 81.36 | -0.20% | 0.27x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 4 | HYPE/USD | 63.57 | 76.67 | -0.03% | 0.30x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 5 | STRK/USD | 0.0445 | 75.70 | +1.43% | 0.75x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1402.13 | 66.13 | -0.03% | 1.19x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.75509 | 64.88 | +0.04% | 1.06x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | CC/USD | 0.07293 | 64.67 | +0.21% | 0.67x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | DRV/USD | 0.30765 | 64.53 | -0.16% | 0.59x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 10 | LINK/USD | 7.05328 | 64.44 | -0.33% | 0.62x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | LIGHTER/USD | 2.225 | 62.46 | -0.31% | 0.71x | WEAK 26/100 | EXTREME 93/100 | Do nothing |
| 12 | CRV/USD | 0.12334 | 58.50 | -0.73% | 0.21x | WEAK 29/100 | EXTREME 87/100 | Do nothing |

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
