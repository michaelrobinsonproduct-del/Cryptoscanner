# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T18:58:41.575150+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51141890616
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e8ee0db3bbcff77c76221d5237ee92fbf492205 (atomic ledger/results publication)
**Ledger generation:** 5055 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 595; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10563 | 112.258 | 96.214 | +9.59% | +0.21% | 4.49x | 7.6 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15308 | 82.315 | 76.021 | +3.66% | +0.29% | 1.49x | 9.1 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.08342 | 64.135 | 66.665 | +3.94% | -0.61% | 1.05x | 7.2 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 45232.2 | 58.808 | 58.635 | +0.52% | -0.06% | 1.05x | 0.0 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | MON/USD | 0.00767 | 57.575 | 49.672 | +3.23% | -1.42% | 3.65x | 13.0 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.429 | 50.735 | 40.017 | +1.77% | -0.15% | 2.15x | 6.7 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9116 | 46.889 | 30.903 | +1.32% | +0.20% | 2.79x | 19.7 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.71651 | 43.387 | 41.760 | +1.71% | +0.07% | 1.13x | 26.9 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | TRX/USD | 0.278538 | 43.217 | 49.402 | +0.39% | +0.06% | 0.35x | 1.8 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CAP/USD | 0.096685 | 37.270 | 40.347 | +1.23% | -0.05% | 0.71x | 3.4 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | FET/USD | 0.0795 | 35.890 | 25.877 | +0.63% | +0.13% | 1.94x | 25.2 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | W/USD | 0.006204 | 35.875 | 27.562 | +1.34% | -1.34% | 3.18x | 25.8 | 2026-12-22T18:58:35.821129+00:00 | Not calibrated | WEAK 38/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.214 | 0.10563 | +0.21% | 4.49x |
| 2 | ONDO/USD | 76.021 | 0.15308 | +0.29% | 1.49x |
| 3 | CC/USD | 66.665 | 0.08342 | -0.61% | 1.05x |
| 4 | XBT/USD | 58.635 | 45232.2 | -0.06% | 1.05x |
| 5 | MON/USD | 49.672 | 0.00767 | -1.42% | 3.65x |
| 6 | TRX/USD | 49.402 | 0.278538 | +0.06% | 0.35x |
| 7 | DGAI/USD | 41.760 | 0.71651 | +0.07% | 1.13x |
| 8 | CAP/USD | 40.347 | 0.096685 | -0.05% | 0.71x |
| 9 | DCR/USD | 40.017 | 7.429 | -0.15% | 2.15x |
| 10 | ATOM/USD | 30.903 | 0.9116 | +0.20% | 2.79x |
| 11 | W/USD | 27.562 | 0.006204 | -1.34% | 3.18x |
| 12 | FET/USD | 25.877 | 0.0795 | +0.13% | 1.94x |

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

- Persisted scans: 5055; predictions: 49285; observations: 3053470.
- Matured sampled outcomes across 1/6/24/48h: 144069; gap abstentions: 49161. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1006 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51141890616 · **Generation:** 5055 · **Legacy run:** 51141890616
**Main quote time:** 2026-12-22T18:58:41.575150+00:00 · **Legacy report time:** 2026-12-22T18:59:21.071950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10563 | 112.26 | +0.21% | 4.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15308 | 82.31 | +0.29% | 1.49x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.08342 | 64.14 | -0.61% | 1.05x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 45232.2 | 58.81 | -0.06% | 1.05x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | MON/USD | 0.00767 | 57.58 | -1.42% | 3.65x | MODERATE 54/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | DCR/USD | 7.429 | 50.73 | -0.15% | 2.15x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 7 | ATOM/USD | 0.9116 | 46.89 | +0.20% | 2.79x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 8 | DGAI/USD ⭐ | 0.71651 | 43.39 | +0.07% | 1.13x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 9 | TRX/USD | 0.278538 | 43.22 | +0.06% | 0.35x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 10 | CAP/USD | 0.096685 | 37.27 | -0.05% | 0.71x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | FET/USD | 0.0795 | 35.89 | +0.13% | 1.94x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |
| 12 | W/USD | 0.006204 | 35.88 | -1.34% | 3.18x | WEAK 38/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1056 | 93.63 | +0.21% | 4.49x | 13531 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15308 | 83.68 | +0.29% | 1.49x | 22919 | STRONG 92/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71591 | 50.13 | +0.07% | 1.13x | 41917 | MODERATE 55/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ALGO/USD, ONDO/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
