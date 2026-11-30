# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T13:04:36.799531+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46423907114
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 98ecd6a93e7f18641c60cbba9a063264b1103900 (atomic ledger/results publication)
**Ledger generation:** 2447 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01663 | 83.123 | 67.487 | +6.06% | +0.55% | 2.29x | 12.0 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ZEC/USD | 768.91 | 70.491 | 70.362 | +2.46% | +0.60% | 0.71x | 3.8 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0581786 | 65.515 | 63.923 | +1.29% | +0.34% | 0.99x | 0.2 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9899 | 63.448 | 61.139 | +1.21% | +0.65% | 0.91x | 4.7 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94123 | 62.546 | 57.545 | +0.37% | +0.33% | 1.33x | 0.1 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04951 | 60.724 | 70.751 | +5.68% | -0.28% | 0.14x | 6.1 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ICP/USD | 1.951 | 57.256 | 43.023 | +1.72% | -0.15% | 12.37x | 5.1 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | FUN/USD | 0.01172 | 56.316 | 50.903 | +3.81% | +1.29% | 0.89x | 17.0 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XLM/USD | 0.1232 | 53.380 | 51.828 | +0.97% | +0.45% | 0.93x | 1.6 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07281 | 52.511 | 58.502 | +5.97% | +0.04% | 0.38x | 28.9 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 6.41 | 48.536 | 41.451 | +0.38% | +0.22% | 1.60x | 3.1 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 12 | DRV/USD | 0.37908 | 47.667 | 47.749 | +2.14% | +1.02% | 0.48x | 4.2 | 2026-11-30T13:04:29.735322+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 70.751 | 0.04951 | -0.28% | 0.14x |
| 2 | ZEC/USD | 70.362 | 768.91 | +0.60% | 0.71x |
| 3 | 2Z/USD | 67.487 | 0.01663 | +0.55% | 2.29x |
| 4 | XDG/USD | 63.923 | 0.0581786 | +0.34% | 0.99x |
| 5 | NEAR/USD | 61.139 | 2.9899 | +0.65% | 0.91x |
| 6 | SYRUP/USD | 58.502 | 0.07281 | +0.04% | 0.38x |
| 7 | XRP/USD | 57.545 | 0.94123 | +0.33% | 1.33x |
| 8 | XLM/USD | 51.828 | 0.1232 | +0.45% | 0.93x |
| 9 | FUN/USD | 50.903 | 0.01172 | +1.29% | 0.89x |
| 10 | DRV/USD | 47.749 | 0.37908 | +1.02% | 0.48x |
| 11 | ICP/USD | 43.023 | 1.951 | -0.15% | 12.37x |
| 12 | AVAX/USD | 41.451 | 6.41 | +0.22% | 1.60x |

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

- Persisted scans: 2447; predictions: 21707; observations: 1482629.
- Matured sampled outcomes across 1/6/24/48h: 56065; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46423907114 · **Generation:** 2447 · **Legacy run:** 46423907114
**Main quote time:** 2026-11-30T13:04:36.799531+00:00 · **Legacy report time:** 2026-11-30T13:05:34.889012+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01663 | 83.12 | +0.55% | 2.29x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | ZEC/USD | 768.91 | 70.49 | +0.60% | 0.71x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | XDG/USD | 0.0581786 | 65.51 | +0.34% | 0.99x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.9899 | 63.45 | +0.65% | 0.91x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD ⭐ | 0.94123 | 62.55 | +0.33% | 1.33x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | SKY/USD | 0.04951 | 60.72 | -0.28% | 0.14x | WEAK 35/100 | VERY_HIGH 81/100 | Watch |
| 7 | ICP/USD | 1.951 | 57.26 | -0.15% | 12.37x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | FUN/USD | 0.01172 | 56.32 | +1.29% | 0.89x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 9 | XLM/USD | 0.1232 | 53.38 | +0.45% | 0.93x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | SYRUP/USD | 0.07281 | 52.51 | +0.04% | 0.38x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 11 | AVAX/USD | 6.41 | 48.54 | +0.22% | 1.60x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 12 | DRV/USD | 0.37908 | 47.67 | +1.02% | 0.48x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01664 | 71.61 | +0.97% | 2.71x | 1582 | STRONG 96/100 | VERY_HIGH 73/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94085 | 56.92 | +0.22% | 1.28x | 20191 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** 2Z/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
