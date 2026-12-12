# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T17:25:26.818481+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49003023244
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 197fc2f87aa571e002d15695d075a025fb40f6ae (atomic ledger/results publication)
**Ledger generation:** 3922 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47860.9 | 77.692 | 68.834 | +1.98% | +0.08% | 1.84x | 0.0 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.7828 | 77.225 | 62.812 | +1.13% | -0.12% | 2.89x | 0.1 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 39.69 | 76.584 | 71.129 | +2.66% | +0.74% | 1.18x | 5.0 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1463.68 | 72.602 | 62.155 | +1.03% | +0.03% | 2.03x | 0.1 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FLR/USD | 0.004313 | 72.208 | 66.019 | +7.48% | +0.16% | 1.54x | 20.9 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.8377 | 66.734 | 68.300 | +9.07% | -0.15% | 0.92x | 42.8 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | WEAK 23/100 | EXTREME 90/100 | Do nothing | WATCH |
| 7 | ENA/USD | 0.0997 | 58.813 | 58.705 | +3.53% | +0.30% | 0.86x | 20.1 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | TAO/USD | 147.6172 | 58.650 | 44.663 | +0.61% | -0.20% | 2.88x | 8.8 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZEC/USD | 729.12 | 56.285 | 65.864 | +1.70% | -0.29% | 0.19x | 2.1 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.271973 | 54.374 | 47.647 | +1.61% | -0.05% | 1.70x | 1.5 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 57.76 | 54.051 | 59.877 | +0.82% | +0.07% | 0.38x | 1.7 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 1.967 | 52.463 | 56.596 | +4.74% | -0.30% | 0.74x | 15.3 | 2026-12-12T17:25:21.031014+00:00 | Not calibrated | WEAK 26/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 71.129 | 39.69 | +0.74% | 1.18x |
| 2 | XBT/USD | 68.834 | 47860.9 | +0.08% | 1.84x |
| 3 | DGAI/USD | 68.300 | 0.8377 | -0.15% | 0.92x |
| 4 | FLR/USD | 66.019 | 0.004313 | +0.16% | 1.54x |
| 5 | ZEC/USD | 65.864 | 729.12 | -0.29% | 0.19x |
| 6 | XRP/USD | 62.812 | 0.7828 | -0.12% | 2.89x |
| 7 | ETH/USD | 62.155 | 1463.68 | +0.03% | 2.03x |
| 8 | SOL/USD | 59.877 | 57.76 | +0.07% | 0.38x |
| 9 | ENA/USD | 58.705 | 0.0997 | +0.30% | 0.86x |
| 10 | LIGHTER/USD | 56.596 | 1.967 | -0.30% | 0.74x |
| 11 | TRX/USD | 47.647 | 0.271973 | -0.05% | 1.70x |
| 12 | TAO/USD | 44.663 | 147.6172 | -0.20% | 2.88x |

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

- Persisted scans: 3922; predictions: 37301; observations: 2373407.
- Matured sampled outcomes across 1/6/24/48h: 108269; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 844 (sampled only; not a success-rate estimate).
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

**Writer:** 49003023244 · **Generation:** 3922 · **Legacy run:** 49003023244
**Main quote time:** 2026-12-12T17:25:26.818481+00:00 · **Legacy report time:** 2026-12-12T17:26:03.694889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47860.9 | 77.69 | +0.08% | 1.84x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD | 0.7828 | 77.23 | -0.12% | 2.89x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD ⭐ | 39.69 | 76.58 | +0.74% | 1.18x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1463.68 | 72.60 | +0.03% | 2.03x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | FLR/USD ⭐ | 0.004313 | 72.21 | +0.16% | 1.54x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 6 | DGAI/USD | 0.8377 | 66.73 | -0.15% | 0.92x | WEAK 23/100 | EXTREME 90/100 | Do nothing |
| 7 | ENA/USD | 0.0997 | 58.81 | +0.30% | 0.86x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 8 | TAO/USD | 147.6172 | 58.65 | -0.20% | 2.88x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | ZEC/USD | 729.12 | 56.28 | -0.29% | 0.19x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.271973 | 54.37 | -0.05% | 1.70x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 57.76 | 54.05 | +0.07% | 0.38x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | LIGHTER/USD | 1.967 | 52.46 | -0.30% | 0.74x | WEAK 26/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47834.6 | 78.65 | +0.08% | 1.84x | 126151 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 39.7 | 77.12 | +0.74% | 1.18x | 19698 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | FLR/USD ⭐ | 0.004313 | 68.64 | +0.16% | 1.54x | 2055 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XBT/USD, LTC/USD, FLR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
