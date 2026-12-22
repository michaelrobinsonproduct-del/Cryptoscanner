# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T13:12:49.392221+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51065653961
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b054ecae776e0223d8f1ce3edad7031d799902a7 (atomic ledger/results publication)
**Ledger generation:** 5021 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10259 | 112.514 | 96.588 | +6.43% | +0.19% | 7.79x | 6.8 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | GEN/USD | 0.03228 | 81.855 | 55.662 | +5.56% | +3.81% | 1.71x | 40.2 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | STRONG 71/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.1525 | 68.319 | 73.265 | +3.26% | -0.72% | 0.86x | 9.2 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73458 | 64.648 | 64.740 | +4.27% | -0.40% | 1.19x | 17.6 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XBT/USD | 45181.9 | 56.849 | 57.853 | +0.41% | +0.07% | 0.87x | 0.0 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | DCR/USD | 7.435 | 52.581 | 37.917 | +1.85% | -0.07% | 3.97x | 12.1 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | LTC/USD | 41.85 | 51.921 | 51.916 | +0.46% | +0.24% | 0.88x | 2.4 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2441 | 42.350 | 47.901 | +2.09% | +0.20% | 0.34x | 12.3 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | FOLD/USD | 0.02513 | 39.294 | 68.429 | +7.95% | -5.29% | 0.59x | 15.9 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | WEAK 20/100 | EXTREME 98/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.08135 | 35.549 | 44.271 | +1.36% | -0.38% | 0.32x | 7.4 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4227 | 26.190 | 28.324 | +0.25% | -1.17% | 1.37x | 19.0 | 2026-12-22T13:12:41.116198+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.588 | 0.10259 | +0.19% | 7.79x |
| 2 | ONDO/USD | 73.265 | 0.1525 | -0.72% | 0.86x |
| 3 | FOLD/USD | 68.429 | 0.02513 | -5.29% | 0.59x |
| 4 | DGAI/USD | 64.740 | 0.73458 | -0.40% | 1.19x |
| 5 | XBT/USD | 57.853 | 45181.9 | +0.07% | 0.87x |
| 6 | GEN/USD | 55.662 | 0.03228 | +3.81% | 1.71x |
| 7 | LTC/USD | 51.916 | 41.85 | +0.24% | 0.88x |
| 8 | WLD/USD | 47.901 | 0.2441 | +0.20% | 0.34x |
| 9 | CC/USD | 44.271 | 0.08135 | -0.38% | 0.32x |
| 10 | DCR/USD | 37.917 | 7.435 | -0.07% | 3.97x |
| 11 | PEARL/USD | 28.324 | 1.4227 | -1.17% | 1.37x |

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

- Persisted scans: 5021; predictions: 48905; observations: 3033378.
- Matured sampled outcomes across 1/6/24/48h: 143141; gap abstentions: 48906. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51065653961 · **Generation:** 5021 · **Legacy run:** 51065653961
**Main quote time:** 2026-12-22T13:12:49.392221+00:00 · **Legacy report time:** 2026-12-22T13:13:26.237357+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10259 | 112.51 | +0.19% | 7.79x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GEN/USD ⭐ | 0.03228 | 81.86 | +3.81% | 1.71x | STRONG 81/100 | EXTREME 87/100 | Do nothing |
| 3 | ONDO/USD | 0.1525 | 68.32 | -0.72% | 0.86x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | DGAI/USD | 0.73458 | 64.65 | -0.40% | 1.19x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 5 | XBT/USD | 45181.9 | 56.85 | +0.07% | 0.87x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 6 | DCR/USD | 7.435 | 52.58 | -0.07% | 3.97x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 7 | LTC/USD | 41.85 | 51.92 | +0.24% | 0.88x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 8 | WLD/USD | 0.2441 | 42.35 | +0.20% | 0.34x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | FOLD/USD | 0.02513 | 39.29 | -5.29% | 0.59x | WEAK 20/100 | EXTREME 98/100 | Do nothing |
| 10 | CC/USD | 0.08135 | 35.55 | -0.38% | 0.32x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEARL/USD | 1.4227 | 26.19 | -1.17% | 1.37x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10259 | 93.56 | +0.19% | 7.79x | 13753 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GEN/USD ⭐ | 0.03228 | 84.97 | +3.81% | 1.71x | 9760 | STRONG 87/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** ALGO/USD, GEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
