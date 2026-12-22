# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T13:03:19.363082+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51063621188
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f716f51fa19c082d9685a35f7a93f7d3d9e87af4 (atomic ledger/results publication)
**Ledger generation:** 5020 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10283 | 106.690 | 94.160 | +6.68% | -0.49% | 3.73x | 11.7 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.73834 | 71.312 | 70.513 | +4.81% | -0.40% | 1.28x | 13.7 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ZEC/USD | 610.96 | 69.162 | 55.585 | +0.28% | -0.28% | 4.07x | 2.8 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15138 | 59.094 | 65.917 | +2.51% | -0.60% | 0.62x | 13.2 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | XBT/USD | 45132.1 | 57.848 | 57.078 | +0.30% | -0.20% | 1.17x | 0.0 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LTC/USD | 41.96 | 56.360 | 52.600 | +0.72% | +0.21% | 1.27x | 4.8 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CC/USD | 0.08179 | 54.369 | 47.566 | +1.91% | -0.66% | 2.01x | 8.5 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DCR/USD | 7.423 | 52.641 | 38.782 | +1.68% | -0.23% | 2.90x | 8.1 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | TRX/USD | 0.27842 | 51.022 | 48.506 | +0.35% | -0.02% | 1.26x | 1.5 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | WEAK 36/100 | HIGH 61/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2455 | 41.685 | 54.135 | +2.68% | -0.93% | 0.22x | 8.2 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | W/USD | 0.006144 | 19.281 | 23.638 | +0.36% | -0.37% | 0.75x | 19.6 | 2026-12-22T13:03:12.979971+00:00 | Not calibrated | WEAK 10/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.160 | 0.10283 | -0.49% | 3.73x |
| 2 | DGAI/USD | 70.513 | 0.73834 | -0.40% | 1.28x |
| 3 | ONDO/USD | 65.917 | 0.15138 | -0.60% | 0.62x |
| 4 | XBT/USD | 57.078 | 45132.1 | -0.20% | 1.17x |
| 5 | ZEC/USD | 55.585 | 610.96 | -0.28% | 4.07x |
| 6 | WLD/USD | 54.135 | 0.2455 | -0.93% | 0.22x |
| 7 | LTC/USD | 52.600 | 41.96 | +0.21% | 1.27x |
| 8 | TRX/USD | 48.506 | 0.27842 | -0.02% | 1.26x |
| 9 | CC/USD | 47.566 | 0.08179 | -0.66% | 2.01x |
| 10 | DCR/USD | 38.782 | 7.423 | -0.23% | 2.90x |
| 11 | W/USD | 23.638 | 0.006144 | -0.37% | 0.75x |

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

- Persisted scans: 5020; predictions: 48894; observations: 3032795.
- Matured sampled outcomes across 1/6/24/48h: 143119; gap abstentions: 48906. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51063621188 · **Generation:** 5020 · **Legacy run:** 51063621188
**Main quote time:** 2026-12-22T13:03:19.363082+00:00 · **Legacy report time:** 2026-12-22T13:04:09.778858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10283 | 106.69 | -0.49% | 3.73x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | DGAI/USD | 0.73834 | 71.31 | -0.40% | 1.28x | WEAK 41/100 | HIGH 67/100 | Watch |
| 3 | ZEC/USD | 610.96 | 69.16 | -0.28% | 4.07x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | ONDO/USD | 0.15138 | 59.09 | -0.60% | 0.62x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | XBT/USD | 45132.1 | 57.85 | -0.20% | 1.17x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | LTC/USD ⭐ | 41.96 | 56.36 | +0.21% | 1.27x | STRONG 73/100 | HIGH 55/100 | Watch |
| 7 | CC/USD | 0.08179 | 54.37 | -0.66% | 2.01x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | DCR/USD | 7.423 | 52.64 | -0.23% | 2.90x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 9 | TRX/USD | 0.27842 | 51.02 | -0.02% | 1.26x | WEAK 36/100 | HIGH 61/100 | Watch |
| 10 | WLD/USD | 0.2455 | 41.68 | -0.93% | 0.22x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | W/USD | 0.006144 | 19.28 | -0.37% | 0.75x | WEAK 10/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.98 | 55.16 | +0.21% | 1.27x | 12196 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
