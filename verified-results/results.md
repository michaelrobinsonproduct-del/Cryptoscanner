# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T10:55:50.189921+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49100331060
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 18368025273b4e4e9c59b6b4e477021e4743fa61 (atomic ledger/results publication)
**Ledger generation:** 3997 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9628 | 84.736 | 70.215 | +4.66% | -0.10% | 3.77x | 4.5 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 4.5978 | 82.358 | 65.853 | +7.72% | +0.30% | 3.17x | 24.2 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 23.418 | 79.123 | 69.671 | +5.16% | -0.04% | 1.97x | 8.6 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ICNT/USD | 0.3089 | 72.816 | 76.682 | +9.07% | +0.42% | 0.40x | 6.5 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | HYPE/USD | 60.69 | 68.830 | 69.879 | +2.36% | -0.25% | 1.02x | 3.3 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 720.18 | 64.484 | 59.889 | +0.87% | -0.29% | 1.60x | 2.4 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02446 | 63.856 | 72.942 | +9.78% | -0.89% | 0.54x | 20.4 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | LTC/USD | 40.49 | 62.500 | 63.950 | +1.63% | +0.20% | 0.76x | 4.9 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.512 | 58.165 | 63.591 | +1.57% | -0.05% | 0.48x | 4.8 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.125016 | 57.381 | 54.409 | +1.71% | +0.09% | 1.25x | 0.1 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | MODERATE 54/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1473.37 | 55.594 | 62.583 | +1.09% | -0.05% | 0.33x | 0.1 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.274837 | 55.014 | 40.474 | +0.77% | -0.09% | 4.26x | 1.7 | 2026-12-13T10:55:41.672021+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ICNT/USD | 76.682 | 0.3089 | +0.42% | 0.40x |
| 2 | KAS/USD | 72.942 | 0.02446 | -0.89% | 0.54x |
| 3 | UNI/USD | 70.215 | 3.9628 | -0.10% | 3.77x |
| 4 | HYPE/USD | 69.879 | 60.69 | -0.25% | 1.02x |
| 5 | VVV/USD | 69.671 | 23.418 | -0.04% | 1.97x |
| 6 | PIEVERSE/USD | 65.853 | 4.5978 | +0.30% | 3.17x |
| 7 | LTC/USD | 63.950 | 40.49 | +0.20% | 0.76x |
| 8 | NEAR/USD | 63.591 | 2.512 | -0.05% | 0.48x |
| 9 | ETH/USD | 62.583 | 1473.37 | -0.05% | 0.33x |
| 10 | ZEC/USD | 59.889 | 720.18 | -0.29% | 1.60x |
| 11 | XLM/USD | 54.409 | 0.125016 | +0.09% | 1.25x |
| 12 | TRX/USD | 40.474 | 0.274837 | -0.09% | 4.26x |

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

- Persisted scans: 3997; predictions: 38192; observations: 2418550.
- Matured sampled outcomes across 1/6/24/48h: 111907; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 935 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49100331060 · **Generation:** 3997 · **Legacy run:** 49100331060
**Main quote time:** 2026-12-13T10:55:50.189921+00:00 · **Legacy report time:** 2026-12-13T10:56:38.116550+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 3.9628 | 84.74 | -0.10% | 3.77x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 4.5978 | 82.36 | +0.30% | 3.17x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD | 23.418 | 79.12 | -0.04% | 1.97x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | ICNT/USD | 0.3089 | 72.82 | +0.42% | 0.40x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 5 | HYPE/USD | 60.69 | 68.83 | -0.25% | 1.02x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 720.18 | 64.48 | -0.29% | 1.60x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | KAS/USD | 0.02446 | 63.86 | -0.89% | 0.54x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 8 | LTC/USD | 40.49 | 62.50 | +0.20% | 0.76x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.512 | 58.17 | -0.05% | 0.48x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.125016 | 57.38 | +0.09% | 1.25x | MODERATE 54/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1473.37 | 55.59 | -0.05% | 0.33x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.274837 | 55.01 | -0.09% | 4.26x | MODERATE 58/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.5978 | 76.79 | +0.30% | 3.17x | 2176 | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 2 | DGAI/USD | 0.84939 | 65.49 | +0.06% | 1.13x | 37563 | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
