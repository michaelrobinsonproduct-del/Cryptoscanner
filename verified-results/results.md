# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T02:09:59.243310+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51488114459
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7f36414423cf83e79b7f8fc1c643fccaf67002b8 (atomic ledger/results publication)
**Ledger generation:** 5222 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0368 | 68.499 | 46.006 | +0.99% | +1.63% | 2.43x | 2.7 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ADA/USD | 0.127765 | 61.356 | 43.719 | +0.26% | +0.53% | 3.35x | 3.1 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16289 | 55.078 | 37.853 | +0.80% | +0.44% | 2.54x | 12.9 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 4.3933 | 54.972 | 39.068 | +0.81% | +0.18% | 10.04x | 4.1 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TAO/USD | 169.9444 | 53.764 | 55.829 | +0.70% | +0.19% | 0.70x | 8.1 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 47199.4 | 53.217 | 57.890 | +0.41% | +0.14% | 0.46x | 0.0 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1533.71 | 51.901 | 58.424 | +0.60% | +0.27% | 0.21x | 1.6 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.77529 | 50.682 | 41.579 | +0.84% | +0.34% | 1.74x | 6.0 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 9 | VVV/USD | 32.619 | 39.034 | 45.919 | +0.68% | -0.11% | 0.37x | 11.3 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.4456 | 36.168 | 42.341 | +0.94% | -0.85% | 0.81x | 0.7 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.896e-06 | 32.761 | 39.023 | +0.28% | -0.05% | 0.40x | 5.1 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.86 | 32.305 | 39.764 | +0.29% | +0.14% | 0.19x | 3.4 | 2026-12-24T02:09:52.241819+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.424 | 1533.71 | +0.27% | 0.21x |
| 2 | XBT/USD | 57.890 | 47199.4 | +0.14% | 0.46x |
| 3 | TAO/USD | 55.829 | 169.9444 | +0.19% | 0.70x |
| 4 | NIGHT/USD | 46.006 | 0.0368 | +1.63% | 2.43x |
| 5 | VVV/USD | 45.919 | 32.619 | -0.11% | 0.37x |
| 6 | ADA/USD | 43.719 | 0.127765 | +0.53% | 3.35x |
| 7 | PEARL/USD | 42.341 | 1.4456 | -0.85% | 0.81x |
| 8 | LINK/USD | 41.579 | 7.77529 | +0.34% | 1.74x |
| 9 | AVAX/USD | 39.764 | 5.86 | +0.14% | 0.19x |
| 10 | UNI/USD | 39.068 | 4.3933 | +0.18% | 10.04x |
| 11 | PEPE/USD | 39.023 | 3.896e-06 | -0.05% | 0.40x |
| 12 | ONDO/USD | 37.853 | 0.16289 | +0.44% | 2.54x |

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

- Persisted scans: 5222; predictions: 50427; observations: 3153690.
- Matured sampled outcomes across 1/6/24/48h: 148878; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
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

**Writer:** 51488114459 · **Generation:** 5222 · **Legacy run:** 51488114459
**Main quote time:** 2026-12-24T02:09:59.243310+00:00 · **Legacy report time:** 2026-12-24T02:10:47.607792+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0368 | 68.50 | +1.63% | 2.43x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD | 0.127765 | 61.36 | +0.53% | 3.35x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD | 0.16289 | 55.08 | +0.44% | 2.54x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD | 4.3933 | 54.97 | +0.18% | 10.04x | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | TAO/USD | 169.9444 | 53.76 | +0.19% | 0.70x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 47199.4 | 53.22 | +0.14% | 0.46x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1533.71 | 51.90 | +0.27% | 0.21x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD ⭐ | 7.77529 | 50.68 | +0.34% | 1.74x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 9 | VVV/USD | 32.619 | 39.03 | -0.11% | 0.37x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | PEARL/USD | 1.4456 | 36.17 | -0.85% | 0.81x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | PEPE/USD | 3.896e-06 | 32.76 | -0.05% | 0.40x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.86 | 32.31 | +0.14% | 0.19x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03678 | 61.56 | +1.52% | 3.55x | 14679 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.77529 | 48.69 | +0.18% | 1.19x | 3582 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
