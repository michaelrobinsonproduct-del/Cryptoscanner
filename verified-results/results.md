# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T13:56:55.038719+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51956788227
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 96a2981b9fe01d3a77c6b3f70af6dbf76a6d849b (atomic ledger/results publication)
**Ledger generation:** 5479 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 4.3589 | 81.152 | 57.114 | +8.55% | +1.81% | 2.96x | 39.5 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | FUN/USD | 0.0092 | 76.249 | 59.611 | +6.98% | +0.33% | 3.50x | 32.7 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | TAO/USD | 178.3901 | 69.490 | 68.834 | +2.68% | +0.29% | 0.92x | 9.9 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VVV/USD | 32.994 | 57.361 | 42.513 | +1.70% | -0.03% | 11.49x | 8.5 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 5 | CAP/USD | 0.107189 | 55.830 | 52.270 | +2.30% | +0.16% | 1.27x | 6.1 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | MODERATE 53/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CC/USD | 0.09064 | 46.672 | 51.647 | +2.18% | -0.40% | 0.70x | 4.4 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.71328 | 29.647 | 37.717 | +1.14% | -0.32% | 0.35x | 28.3 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | WEAK 10/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | DCR/USD | 7.638 | 25.628 | 25.846 | +0.43% | -0.13% | 1.04x | 15.7 | 2026-12-26T13:56:50.732687+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 68.834 | 178.3901 | +0.29% | 0.92x |
| 2 | FUN/USD | 59.611 | 0.0092 | +0.33% | 3.50x |
| 3 | PIEVERSE/USD | 57.114 | 4.3589 | +1.81% | 2.96x |
| 4 | CAP/USD | 52.270 | 0.107189 | +0.16% | 1.27x |
| 5 | CC/USD | 51.647 | 0.09064 | -0.40% | 0.70x |
| 6 | VVV/USD | 42.513 | 32.994 | -0.03% | 11.49x |
| 7 | DGAI/USD | 37.717 | 0.71328 | -0.32% | 0.35x |
| 8 | DCR/USD | 25.846 | 7.638 | -0.13% | 1.04x |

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

- Persisted scans: 5479; predictions: 53068; observations: 3308645.
- Matured sampled outcomes across 1/6/24/48h: 159842; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51956788227 · **Generation:** 5479 · **Legacy run:** 51956788227
**Main quote time:** 2026-12-26T13:56:55.038719+00:00 · **Legacy report time:** 2026-12-26T13:57:24.639472+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.3589 | 81.15 | +1.81% | 2.96x | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 2 | FUN/USD ⭐ | 0.0092 | 76.25 | +0.33% | 3.50x | STRONG 93/100 | VERY_HIGH 79/100 | Watch |
| 3 | TAO/USD | 178.3901 | 69.49 | +0.29% | 0.92x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD | 32.994 | 57.36 | -0.03% | 11.49x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 5 | CAP/USD ⭐ | 0.107189 | 55.83 | +0.16% | 1.27x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 6 | CC/USD | 0.09064 | 46.67 | -0.40% | 0.70x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DGAI/USD | 0.71328 | 29.65 | -0.32% | 0.35x | WEAK 10/100 | EXTREME 88/100 | Do nothing |
| 8 | DCR/USD | 7.638 | 25.63 | -0.13% | 1.04x | WEAK 18/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.0092 | 73.91 | +0.33% | 3.50x | 1962 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 4.3589 | 70.72 | +1.81% | 2.96x | 1002 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 3 | CAP/USD ⭐ | 0.107189 | 59.57 | +0.16% | 1.27x | 8076 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, FUN/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
