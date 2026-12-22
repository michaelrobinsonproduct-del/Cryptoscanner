# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:28:18.024838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51010158663
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05d8fdfe430eba842aff7f64958657c8de2f38f9 (atomic ledger/results publication)
**Ledger generation:** 4993 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.154 | 79.615 | 80.082 | +4.28% | -0.09% | 1.00x | 9.8 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 45120 | 60.794 | 56.890 | +0.27% | +0.42% | 1.18x | 0.0 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | BCH/USD | 177.13 | 56.569 | 38.555 | +0.39% | +0.60% | 4.15x | 4.5 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DCR/USD | 7.444 | 56.473 | 43.706 | +1.97% | +0.04% | 2.26x | 2.7 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 5 | CC/USD | 0.08279 | 55.228 | 55.815 | +3.15% | +0.53% | 0.68x | 6.0 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.73143 | 52.601 | 56.191 | +3.83% | -0.48% | 0.88x | 28.5 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | FET/USD | 0.081 | 42.686 | 40.841 | +2.53% | +0.00% | 1.18x | 24.6 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.44 | 38.462 | 39.249 | +1.47% | +0.01% | 0.92x | 13.2 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.097006 | 37.603 | 38.166 | +1.57% | +0.27% | 0.81x | 9.5 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PROS/USD | 0.6684 | 18.056 | 27.960 | +0.38% | -2.65% | 1.33x | 12.0 | 2026-12-22T08:28:10.389933+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 80.082 | 0.154 | -0.09% | 1.00x |
| 2 | XBT/USD | 56.890 | 45120 | +0.42% | 1.18x |
| 3 | DGAI/USD | 56.191 | 0.73143 | -0.48% | 0.88x |
| 4 | CC/USD | 55.815 | 0.08279 | +0.53% | 0.68x |
| 5 | DCR/USD | 43.706 | 7.444 | +0.04% | 2.26x |
| 6 | FET/USD | 40.841 | 0.081 | +0.00% | 1.18x |
| 7 | PEARL/USD | 39.249 | 1.44 | +0.01% | 0.92x |
| 8 | BCH/USD | 38.555 | 177.13 | +0.60% | 4.15x |
| 9 | CAP/USD | 38.166 | 0.097006 | +0.27% | 0.81x |
| 10 | PROS/USD | 27.960 | 0.6684 | -2.65% | 1.33x |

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

- Persisted scans: 4993; predictions: 48582; observations: 3016884.
- Matured sampled outcomes across 1/6/24/48h: 142391; gap abstentions: 48714. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51010158663 · **Generation:** 4993 · **Legacy run:** 51010158663
**Main quote time:** 2026-12-22T08:28:18.024838+00:00 · **Legacy report time:** 2026-12-22T08:29:04.743350+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.154 | 79.62 | -0.09% | 1.00x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD ⭐ | 45120 | 60.79 | +0.42% | 1.18x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | BCH/USD | 177.13 | 56.57 | +0.60% | 4.15x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | DCR/USD | 7.444 | 56.47 | +0.04% | 2.26x | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | CC/USD | 0.08279 | 55.23 | +0.53% | 0.68x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.73143 | 52.60 | -0.48% | 0.88x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | FET/USD | 0.081 | 42.69 | +0.00% | 1.18x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 8 | PEARL/USD | 1.44 | 38.46 | +0.01% | 0.92x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | CAP/USD | 0.097006 | 37.60 | +0.27% | 0.81x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 10 | PROS/USD | 0.6684 | 18.06 | -2.65% | 1.33x | WEAK 24/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45200.4 | 59.34 | +0.42% | 1.18x | 159872 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
