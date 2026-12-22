# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T18:42:26.578128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51138466248
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 63c168ad5645800f90d2309048a333050d9fd6d9 (atomic ledger/results publication)
**Ledger generation:** 5053 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10538 | 109.876 | 93.829 | +9.33% | +0.21% | 3.30x | 12.3 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15358 | 102.245 | 77.430 | +4.00% | +1.96% | 3.09x | 11.1 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.08382 | 83.892 | 72.506 | +4.44% | -0.72% | 3.00x | 2.4 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00772 | 71.778 | 54.184 | +3.90% | +0.52% | 11.62x | 13.0 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | TRX/USD | 0.27848 | 63.663 | 49.167 | +0.37% | +0.05% | 2.43x | 2.0 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 45195.9 | 57.856 | 58.071 | +0.44% | +0.29% | 0.84x | 0.0 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | BNB/USD | 442.2 | 54.273 | 37.981 | +0.27% | +0.26% | 3.66x | 2.5 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.9136 | 50.904 | 33.041 | +1.54% | +0.57% | 3.91x | 18.6 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | GEN/USD | 0.03392 | 49.572 | 65.974 | +10.92% | -2.42% | 0.57x | 35.1 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | WEAK 15/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | W/USD | 0.006278 | 45.877 | 44.125 | +2.55% | +0.22% | 1.06x | 9.6 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.06267 | 45.210 | 46.131 | +3.45% | +0.06% | 0.88x | 17.6 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.7149 | 44.174 | 46.946 | +1.48% | -0.63% | 1.04x | 13.1 | 2026-12-22T18:42:17.420353+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.829 | 0.10538 | +0.21% | 3.30x |
| 2 | ONDO/USD | 77.430 | 0.15358 | +1.96% | 3.09x |
| 3 | CC/USD | 72.506 | 0.08382 | -0.72% | 3.00x |
| 4 | GEN/USD | 65.974 | 0.03392 | -2.42% | 0.57x |
| 5 | XBT/USD | 58.071 | 45195.9 | +0.29% | 0.84x |
| 6 | MON/USD | 54.184 | 0.00772 | +0.52% | 11.62x |
| 7 | TRX/USD | 49.167 | 0.27848 | +0.05% | 2.43x |
| 8 | DGAI/USD | 46.946 | 0.7149 | -0.63% | 1.04x |
| 9 | SYRUP/USD | 46.131 | 0.06267 | +0.06% | 0.88x |
| 10 | W/USD | 44.125 | 0.006278 | +0.22% | 1.06x |
| 11 | BNB/USD | 37.981 | 442.2 | +0.26% | 3.66x |
| 12 | ATOM/USD | 33.041 | 0.9136 | +0.57% | 3.91x |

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

- Persisted scans: 5053; predictions: 49261; observations: 3052280.
- Matured sampled outcomes across 1/6/24/48h: 144026; gap abstentions: 49142. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1006 (sampled only; not a success-rate estimate).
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

**Writer:** 51138466248 · **Generation:** 5053 · **Legacy run:** 51138466248
**Main quote time:** 2026-12-22T18:42:26.578128+00:00 · **Legacy report time:** 2026-12-22T18:43:11.933860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10538 | 109.88 | +0.21% | 3.30x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15358 | 102.25 | +1.96% | 3.09x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD | 0.08382 | 83.89 | -0.72% | 3.00x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | MON/USD ⭐ | 0.00772 | 71.78 | +0.52% | 11.62x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 5 | TRX/USD | 0.27848 | 63.66 | +0.05% | 2.43x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 45195.9 | 57.86 | +0.29% | 0.84x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | BNB/USD | 442.2 | 54.27 | +0.26% | 3.66x | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | ATOM/USD | 0.9136 | 50.90 | +0.57% | 3.91x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 9 | GEN/USD | 0.03392 | 49.57 | -2.42% | 0.57x | WEAK 15/100 | EXTREME 92/100 | Do nothing |
| 10 | W/USD | 0.006278 | 45.88 | +0.22% | 1.06x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 11 | SYRUP/USD | 0.06267 | 45.21 | +0.06% | 0.88x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 12 | DGAI/USD | 0.7149 | 44.17 | -0.63% | 1.04x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10539 | 99.14 | +0.21% | 3.30x | 13623 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15303 | 94.36 | +1.96% | 3.09x | 23239 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00773 | 77.92 | +0.52% | 11.62x | 2203 | STRONG 99/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, ONDO/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
