# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T13:27:26.248203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52114576226
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 128c6c8a09157140f4bbc301c1d024b5e1544a62 (atomic ledger/results publication)
**Ledger generation:** 5575 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 188.6654 | 81.604 | 62.706 | +1.60% | +0.78% | 4.53x | 6.9 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 390.77 | 69.951 | 54.915 | +0.43% | +0.26% | 2.37x | 6.1 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5765 | 63.483 | 48.309 | +1.10% | +0.03% | 9.45x | 1.7 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 60.53 | 62.123 | 61.300 | +1.02% | +0.17% | 1.00x | 1.7 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 49837.4 | 59.769 | 62.648 | +1.09% | +0.09% | 0.67x | 0.0 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 42.9 | 58.630 | 56.471 | +1.71% | +0.14% | 1.15x | 2.3 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1595.3 | 57.917 | 62.589 | +1.09% | +0.02% | 0.52x | 0.1 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.87492 | 55.569 | 40.756 | +0.75% | -0.04% | 7.86x | 3.6 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TRX/USD | 0.287269 | 51.671 | 36.939 | +0.55% | -0.05% | 12.09x | 1.4 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ZEC/USD | 806.06 | 49.941 | 54.998 | +0.30% | -0.16% | 0.57x | 4.2 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.794 | 48.250 | 37.295 | +0.68% | +0.14% | 2.03x | 5.2 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03895 | 45.380 | 49.250 | +1.59% | +0.33% | 0.45x | 2.6 | 2026-12-27T13:27:18.504122+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 62.706 | 188.6654 | +0.78% | 4.53x |
| 2 | XBT/USD | 62.648 | 49837.4 | +0.09% | 0.67x |
| 3 | ETH/USD | 62.589 | 1595.3 | +0.02% | 0.52x |
| 4 | SOL/USD | 61.300 | 60.53 | +0.17% | 1.00x |
| 5 | LTC/USD | 56.471 | 42.9 | +0.14% | 1.15x |
| 6 | ZEC/USD | 54.998 | 806.06 | -0.16% | 0.57x |
| 7 | XMR/USD | 54.915 | 390.77 | +0.26% | 2.37x |
| 8 | NIGHT/USD | 49.250 | 0.03895 | +0.33% | 0.45x |
| 9 | SUI/USD | 48.309 | 0.5765 | +0.03% | 9.45x |
| 10 | LINK/USD | 40.756 | 7.87492 | -0.04% | 7.86x |
| 11 | AVAX/USD | 37.295 | 5.794 | +0.14% | 2.03x |
| 12 | TRX/USD | 36.939 | 0.287269 | -0.05% | 12.09x |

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

- Persisted scans: 5575; predictions: 53776; observations: 3366595.
- Matured sampled outcomes across 1/6/24/48h: 163007; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52114576226 · **Generation:** 5575 · **Legacy run:** 52114576226
**Main quote time:** 2026-12-27T13:27:26.248203+00:00 · **Legacy report time:** 2026-12-27T13:27:57.450085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 188.6654 | 81.60 | +0.78% | 4.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 390.77 | 69.95 | +0.26% | 2.37x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.5765 | 63.48 | +0.03% | 9.45x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 60.53 | 62.12 | +0.17% | 1.00x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 49837.4 | 59.77 | +0.09% | 0.67x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD ⭐ | 42.9 | 58.63 | +0.14% | 1.15x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1595.3 | 57.92 | +0.02% | 0.52x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.87492 | 55.57 | -0.04% | 7.86x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | TRX/USD | 0.287269 | 51.67 | -0.05% | 12.09x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | ZEC/USD | 806.06 | 49.94 | -0.16% | 0.57x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AVAX/USD | 5.794 | 48.25 | +0.14% | 2.03x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | NIGHT/USD | 0.03895 | 45.38 | +0.33% | 0.45x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 188.6654 | 70.02 | +0.78% | 4.53x | 14228 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 42.9 | 63.24 | +0.14% | 1.15x | 9050 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD | 0.70064 | 55.52 | +0.30% | 1.11x | 37386 | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | CT/USD | 0.1605 | 54.45 | +0.94% | 1.28x | 880 | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TAO/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
