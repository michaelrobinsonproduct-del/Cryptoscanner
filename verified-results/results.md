# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T16:35:14.787464+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48997840875
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b02b04fa74c09fc6ab0756ac37d850e1944e6866 (atomic ledger/results publication)
**Ledger generation:** 3918 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 729.11 | 78.524 | 64.209 | +1.70% | -0.14% | 5.64x | 5.3 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | FLR/USD | 0.004276 | 76.554 | 69.385 | +6.55% | -0.23% | 1.83x | 14.0 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XBT/USD | 48155.4 | 76.259 | 73.226 | +2.61% | -0.04% | 1.32x | 0.0 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.9 | 75.384 | 61.590 | +1.06% | -0.24% | 2.57x | 1.7 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1469.56 | 65.716 | 64.996 | +1.43% | -0.14% | 1.14x | 0.1 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.783 | 65.462 | 51.584 | +1.81% | -0.22% | 4.65x | 1.7 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 39.34 | 61.331 | 66.041 | +1.76% | -0.05% | 0.55x | 2.5 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BNB/USD | 451.85 | 59.312 | 44.876 | +1.42% | -0.11% | 3.06x | 3.5 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78612 | 58.757 | 65.306 | +1.55% | +0.03% | 0.33x | 1.1 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.123929 | 58.489 | 48.498 | +0.45% | +0.13% | 1.93x | 1.5 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ENA/USD | 0.0989 | 49.538 | 52.582 | +2.70% | -0.20% | 0.80x | 20.3 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 1.96 | 49.044 | 51.458 | +4.37% | -0.41% | 0.96x | 20.4 | 2026-12-12T16:35:06.859677+00:00 | Not calibrated | WEAK 20/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 73.226 | 48155.4 | -0.04% | 1.32x |
| 2 | FLR/USD | 69.385 | 0.004276 | -0.23% | 1.83x |
| 3 | LTC/USD | 66.041 | 39.34 | -0.05% | 0.55x |
| 4 | XRP/USD | 65.306 | 0.78612 | +0.03% | 0.33x |
| 5 | ETH/USD | 64.996 | 1469.56 | -0.14% | 1.14x |
| 6 | ZEC/USD | 64.209 | 729.11 | -0.14% | 5.64x |
| 7 | SOL/USD | 61.590 | 57.9 | -0.24% | 2.57x |
| 8 | ENA/USD | 52.582 | 0.0989 | -0.20% | 0.80x |
| 9 | AVAX/USD | 51.584 | 5.783 | -0.22% | 4.65x |
| 10 | LIGHTER/USD | 51.458 | 1.96 | -0.41% | 0.96x |
| 11 | XLM/USD | 48.498 | 0.123929 | +0.13% | 1.93x |
| 12 | BNB/USD | 44.876 | 451.85 | -0.11% | 3.06x |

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

- Persisted scans: 3918; predictions: 37253; observations: 2371003.
- Matured sampled outcomes across 1/6/24/48h: 108126; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 842 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48997840875 · **Generation:** 3918 · **Legacy run:** 48997840875
**Main quote time:** 2026-12-12T16:35:14.787464+00:00 · **Legacy report time:** 2026-12-12T16:35:51.048845+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 729.11 | 78.52 | -0.14% | 5.64x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | FLR/USD | 0.004276 | 76.55 | -0.23% | 1.83x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 3 | XBT/USD | 48155.4 | 76.26 | -0.04% | 1.32x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.9 | 75.38 | -0.24% | 2.57x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1469.56 | 65.72 | -0.14% | 1.14x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | AVAX/USD | 5.783 | 65.46 | -0.22% | 4.65x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 39.34 | 61.33 | -0.05% | 0.55x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | BNB/USD | 451.85 | 59.31 | -0.11% | 3.06x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD | 0.78612 | 58.76 | +0.03% | 0.33x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.123929 | 58.49 | +0.13% | 1.93x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 11 | ENA/USD | 0.0989 | 49.54 | -0.20% | 0.80x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | LIGHTER/USD | 1.96 | 49.04 | -0.41% | 0.96x | WEAK 20/100 | EXTREME 92/100 | Do nothing |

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
