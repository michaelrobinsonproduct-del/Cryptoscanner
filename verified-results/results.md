# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T16:39:26.289964+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51111161507
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3cd0773cc9bd9548c48dc0da88c97390f680d690 (atomic ledger/results publication)
**Ledger generation:** 5042 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10412 | 83.873 | 94.713 | +8.02% | -0.42% | 0.13x | 10.6 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | CC/USD | 0.08466 | 67.169 | 77.029 | +5.48% | -0.26% | 0.14x | 5.9 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 45415.6 | 60.943 | 61.488 | +0.93% | +0.35% | 0.77x | 0.0 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4558 | 60.635 | 52.034 | +2.59% | +0.00% | 1.86x | 4.1 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 65/100 | HIGH 60/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72721 | 50.320 | 52.500 | +3.23% | -0.54% | 1.05x | 26.8 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.098153 | 50.094 | 49.516 | +2.77% | +1.24% | 0.44x | 6.1 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | LTC/USD | 41.83 | 50.064 | 49.931 | +0.41% | +0.02% | 1.00x | 4.8 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.14891 | 49.615 | 55.452 | +0.83% | -1.29% | 1.06x | 10.8 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.278703 | 47.471 | 49.396 | +0.45% | -0.08% | 0.85x | 0.0 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | STRK/USD | 0.05007 | 45.118 | 50.653 | +2.83% | +0.30% | 0.30x | 14.0 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | BNB/USD | 442.48 | 40.771 | 38.182 | +0.34% | +0.33% | 1.09x | 2.0 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | GRASS/USD | 0.3005 | 36.956 | 44.454 | +2.38% | +0.33% | 0.08x | 10.0 | 2026-12-22T16:39:19.489293+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.713 | 0.10412 | -0.42% | 0.13x |
| 2 | CC/USD | 77.029 | 0.08466 | -0.26% | 0.14x |
| 3 | XBT/USD | 61.488 | 45415.6 | +0.35% | 0.77x |
| 4 | ONDO/USD | 55.452 | 0.14891 | -1.29% | 1.06x |
| 5 | DGAI/USD | 52.500 | 0.72721 | -0.54% | 1.05x |
| 6 | PEARL/USD | 52.034 | 1.4558 | +0.00% | 1.86x |
| 7 | STRK/USD | 50.653 | 0.05007 | +0.30% | 0.30x |
| 8 | LTC/USD | 49.931 | 41.83 | +0.02% | 1.00x |
| 9 | CAP/USD | 49.516 | 0.098153 | +1.24% | 0.44x |
| 10 | TRX/USD | 49.396 | 0.278703 | -0.08% | 0.85x |
| 11 | GRASS/USD | 44.454 | 0.3005 | +0.33% | 0.08x |
| 12 | BNB/USD | 38.182 | 442.48 | +0.33% | 1.09x |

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

- Persisted scans: 5042; predictions: 49149; observations: 3045758.
- Matured sampled outcomes across 1/6/24/48h: 143680; gap abstentions: 49061. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51111161507 · **Generation:** 5042 · **Legacy run:** 51111161507
**Main quote time:** 2026-12-22T16:39:26.289964+00:00 · **Legacy report time:** 2026-12-22T16:40:18.804419+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10412 | 83.87 | -0.42% | 0.13x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | CC/USD | 0.08466 | 67.17 | -0.26% | 0.14x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 45415.6 | 60.94 | +0.35% | 0.77x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | PEARL/USD | 1.4558 | 60.63 | +0.00% | 1.86x | MODERATE 65/100 | HIGH 60/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.72721 | 50.32 | -0.54% | 1.05x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 6 | CAP/USD | 0.098153 | 50.09 | +1.24% | 0.44x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 7 | LTC/USD ⭐ | 41.83 | 50.06 | +0.02% | 1.00x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | ONDO/USD | 0.14891 | 49.61 | -1.29% | 1.06x | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing |
| 9 | TRX/USD | 0.278703 | 47.47 | -0.08% | 0.85x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 10 | STRK/USD | 0.05007 | 45.12 | +0.30% | 0.30x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 11 | BNB/USD | 442.48 | 40.77 | +0.33% | 1.09x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | GRASS/USD | 0.3005 | 36.96 | +0.33% | 0.08x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73015 | 75.33 | +0.40% | 1.09x | 42086 | MODERATE 68/100 | VERY_HIGH 84/100 | Watch |
| 2 | DCR/USD | 7.48 | 53.35 | +0.13% | 1.20x | 2924 | MODERATE 47/100 | VERY_HIGH 80/100 | Watch |
| 3 | LTC/USD ⭐ | 41.78 | 48.47 | +0.17% | 1.16x | 12037 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DGAI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
