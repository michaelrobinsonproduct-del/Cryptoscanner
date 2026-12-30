# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T04:09:50.031591+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52675990350
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 50687ce699d11eb9335594b45f153ec78c5b5de9 (atomic ledger/results publication)
**Ledger generation:** 5893 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.52 | 86.755 | 69.259 | +2.43% | +0.52% | 2.49x | 5.5 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09362 | 80.780 | 83.391 | +4.51% | +0.18% | 0.65x | 1.1 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06237 | 73.292 | 84.942 | +6.29% | -0.84% | 0.26x | 11.2 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003417 | 72.148 | 71.249 | +4.27% | +0.41% | 0.88x | 5.9 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BASED/USD | 0.06295 | 69.566 | 59.433 | +4.52% | -0.97% | 3.35x | 9.5 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04209 | 59.209 | 63.195 | +3.14% | -0.43% | 0.81x | 7.1 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11423 | 54.977 | 55.567 | +0.52% | +0.33% | 0.77x | 6.1 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AVNT/USD | 0.05039 | 51.452 | 65.875 | +11.95% | -2.65% | 0.88x | 19.9 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | WEAK 26/100 | EXTREME 90/100 | Do nothing | WATCH |
| 9 | TAO/USD | 178.5398 | 47.595 | 56.594 | +0.79% | -0.62% | 0.41x | 7.9 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LUNA/USD | 3.645e-05 | 34.516 | 20.064 | +0.64% | -0.11% | 8.60x | 30.3 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | WEAK 37/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | ENSO/USD | 0.3191 | 30.854 | 37.381 | +1.17% | -1.48% | 1.09x | 3.1 | 2026-12-30T04:09:41.801224+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 84.942 | 0.06237 | -0.84% | 0.26x |
| 2 | CC/USD | 83.391 | 0.09362 | +0.18% | 0.65x |
| 3 | PENGU/USD | 71.249 | 0.003417 | +0.41% | 0.88x |
| 4 | VVV/USD | 69.259 | 36.52 | +0.52% | 2.49x |
| 5 | AVNT/USD | 65.875 | 0.05039 | -2.65% | 0.88x |
| 6 | NIGHT/USD | 63.195 | 0.04209 | -0.43% | 0.81x |
| 7 | BASED/USD | 59.433 | 0.06295 | -0.97% | 3.35x |
| 8 | TAO/USD | 56.594 | 178.5398 | -0.62% | 0.41x |
| 9 | ALGO/USD | 55.567 | 0.11423 | +0.33% | 0.77x |
| 10 | ENSO/USD | 37.381 | 0.3191 | -1.48% | 1.09x |
| 11 | LUNA/USD | 20.064 | 3.645e-05 | -0.11% | 8.60x |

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

- Persisted scans: 5893; predictions: 56746; observations: 3558843.
- Matured sampled outcomes across 1/6/24/48h: 172915; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52675990350 · **Generation:** 5893 · **Legacy run:** 52675990350
**Main quote time:** 2026-12-30T04:09:50.031591+00:00 · **Legacy report time:** 2026-12-30T04:10:24.279682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.52 | 86.76 | +0.52% | 2.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.09362 | 80.78 | +0.18% | 0.65x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.06237 | 73.29 | -0.84% | 0.26x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 4 | PENGU/USD | 0.003417 | 72.15 | +0.41% | 0.88x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | BASED/USD | 0.06295 | 69.57 | -0.97% | 3.35x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 6 | NIGHT/USD | 0.04209 | 59.21 | -0.43% | 0.81x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | ALGO/USD | 0.11423 | 54.98 | +0.33% | 0.77x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | AVNT/USD | 0.05039 | 51.45 | -2.65% | 0.88x | WEAK 26/100 | EXTREME 90/100 | Do nothing |
| 9 | TAO/USD | 178.5398 | 47.60 | -0.62% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LUNA/USD | 3.645e-05 | 34.52 | -0.11% | 8.60x | WEAK 37/100 | EXTREME 85/100 | Do nothing |
| 11 | ENSO/USD | 0.3191 | 30.85 | -1.48% | 1.09x | WEAK 25/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.52 | 76.31 | +0.72% | 3.33x | 14062 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
