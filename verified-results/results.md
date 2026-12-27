# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T12:57:22.744639+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52111018008
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d8863f205d8b8c177cc2b4dceb6758baaf7b1d9 (atomic ledger/results publication)
**Ledger generation:** 5573 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.6715 | 74.790 | 61.495 | +2.81% | -0.34% | 7.53x | 0.2 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 49758.3 | 57.327 | 61.525 | +0.93% | +0.09% | 0.54x | 0.0 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SOL/USD | 60.4 | 56.529 | 59.779 | +0.80% | +0.10% | 0.63x | 1.7 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 805.83 | 54.836 | 54.860 | +0.27% | +0.43% | 0.78x | 4.1 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XMR/USD | 390.44 | 53.676 | 55.087 | +0.34% | +0.35% | 0.68x | 4.6 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1591.63 | 52.823 | 60.961 | +0.86% | +0.03% | 0.17x | 0.1 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | STRK/USD | 0.0623 | 49.023 | 48.106 | +2.11% | +0.29% | 0.95x | 11.2 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10783 | 48.992 | 58.880 | +1.57% | -0.06% | 0.04x | 2.8 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TAO/USD | 186.4756 | 47.195 | 53.653 | +0.42% | -0.05% | 0.38x | 8.5 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LTC/USD | 42.7 | 43.440 | 53.011 | +1.23% | -0.14% | 0.11x | 2.3 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.03877 | 42.369 | 45.956 | +1.12% | -0.41% | 0.85x | 2.6 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5748 | 39.134 | 46.470 | +0.81% | +0.14% | 0.20x | 1.7 | 2026-12-27T12:57:14.744521+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.525 | 49758.3 | +0.09% | 0.54x |
| 2 | UNI/USD | 61.495 | 4.6715 | -0.34% | 7.53x |
| 3 | ETH/USD | 60.961 | 1591.63 | +0.03% | 0.17x |
| 4 | SOL/USD | 59.779 | 60.4 | +0.10% | 0.63x |
| 5 | ALGO/USD | 58.880 | 0.10783 | -0.06% | 0.04x |
| 6 | XMR/USD | 55.087 | 390.44 | +0.35% | 0.68x |
| 7 | ZEC/USD | 54.860 | 805.83 | +0.43% | 0.78x |
| 8 | TAO/USD | 53.653 | 186.4756 | -0.05% | 0.38x |
| 9 | LTC/USD | 53.011 | 42.7 | -0.14% | 0.11x |
| 10 | STRK/USD | 48.106 | 0.0623 | +0.29% | 0.95x |
| 11 | SUI/USD | 46.470 | 0.5748 | +0.14% | 0.20x |
| 12 | NIGHT/USD | 45.956 | 0.03877 | -0.41% | 0.85x |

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

- Persisted scans: 5573; predictions: 53752; observations: 3365387.
- Matured sampled outcomes across 1/6/24/48h: 162928; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52111018008 · **Generation:** 5573 · **Legacy run:** 52111018008
**Main quote time:** 2026-12-27T12:57:22.744639+00:00 · **Legacy report time:** 2026-12-27T12:57:53.784304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.6715 | 74.79 | -0.34% | 7.53x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 49758.3 | 57.33 | +0.09% | 0.54x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 3 | SOL/USD | 60.4 | 56.53 | +0.10% | 0.63x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 805.83 | 54.84 | +0.43% | 0.78x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | XMR/USD | 390.44 | 53.68 | +0.35% | 0.68x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1591.63 | 52.82 | +0.03% | 0.17x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | STRK/USD | 0.0623 | 49.02 | +0.29% | 0.95x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.10783 | 48.99 | -0.06% | 0.04x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TAO/USD | 186.4756 | 47.20 | -0.05% | 0.38x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LTC/USD | 42.7 | 43.44 | -0.14% | 0.11x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NIGHT/USD | 0.03877 | 42.37 | -0.41% | 0.85x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 12 | SUI/USD | 0.5748 | 39.13 | +0.14% | 0.20x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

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
