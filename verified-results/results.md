# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T03:40:21.143783+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51501571887
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 793366926248c7fb834bec9200b52171df79b560 (atomic ledger/results publication)
**Ledger generation:** 5230 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.16362 | 59.684 | 43.796 | +1.26% | +0.18% | 6.54x | 8.0 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00848 | 58.029 | 35.852 | +1.44% | +1.44% | 6.28x | 23.6 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1267 | 56.490 | 42.291 | +0.56% | +0.56% | 2.14x | 7.9 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 170.0532 | 49.698 | 56.131 | +0.76% | -0.19% | 0.45x | 8.4 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.11753 | 49.556 | 33.875 | +1.24% | +0.14% | 3.77x | 20.5 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XTEN/USD | 0.1738 | 33.511 | 37.185 | +3.39% | +0.23% | 0.52x | 34.6 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | WEAK 37/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07958 | 32.637 | 40.090 | +0.73% | -0.59% | 0.55x | 1.3 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.3805 | 28.752 | 36.987 | +0.51% | -0.21% | 0.28x | 4.1 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | KAS/USD | 0.02287 | 22.207 | 25.317 | +0.31% | -0.04% | 0.71x | 17.5 | 2026-12-24T03:40:14.873314+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 56.131 | 170.0532 | -0.19% | 0.45x |
| 2 | ONDO/USD | 43.796 | 0.16362 | +0.18% | 6.54x |
| 3 | ENA/USD | 42.291 | 0.1267 | +0.56% | 2.14x |
| 4 | CC/USD | 40.090 | 0.07958 | -0.59% | 0.55x |
| 5 | XTEN/USD | 37.185 | 0.1738 | +0.23% | 0.52x |
| 6 | UNI/USD | 36.987 | 4.3805 | -0.21% | 0.28x |
| 7 | MON/USD | 35.852 | 0.00848 | +1.44% | 6.28x |
| 8 | USELESS/USD | 33.875 | 0.11753 | +0.14% | 3.77x |
| 9 | KAS/USD | 25.317 | 0.02287 | -0.04% | 0.71x |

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

- Persisted scans: 5230; predictions: 50507; observations: 3158506.
- Matured sampled outcomes across 1/6/24/48h: 149101; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1079 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51501571887 · **Generation:** 5230 · **Legacy run:** 51501571887
**Main quote time:** 2026-12-24T03:40:21.143783+00:00 · **Legacy report time:** 2026-12-24T03:41:15.318215+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.16362 | 59.68 | +0.18% | 6.54x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | MON/USD ⭐ | 0.00848 | 58.03 | +1.44% | 6.28x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 3 | ENA/USD | 0.1267 | 56.49 | +0.56% | 2.14x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 170.0532 | 49.70 | -0.19% | 0.45x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | USELESS/USD ⭐ | 0.11753 | 49.56 | +0.14% | 3.77x | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 6 | XTEN/USD | 0.1738 | 33.51 | +0.23% | 0.52x | WEAK 37/100 | EXTREME 94/100 | Do nothing |
| 7 | CC/USD | 0.07958 | 32.64 | -0.59% | 0.55x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | UNI/USD | 4.3805 | 28.75 | -0.21% | 0.28x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | KAS/USD | 0.02287 | 22.21 | -0.04% | 0.71x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00847 | 54.68 | +1.44% | 6.28x | 5752 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.16349 | 50.34 | +0.18% | 6.54x | 8222 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.11724 | 45.54 | +0.14% | 3.77x | 3418 | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ONDO/USD, MON/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
