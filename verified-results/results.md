# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T18:14:41.093036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51132190893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e0e477d5ba266dbad658c6b9847c7e6e0b7a192d (atomic ledger/results publication)
**Ledger generation:** 5051 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 594; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1048 | 91.362 | 91.879 | +8.72% | +0.27% | 0.81x | 16.2 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.08575 | 79.639 | 83.634 | +6.84% | +0.72% | 0.24x | 8.2 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.72269 | 54.292 | 56.177 | +2.58% | -0.48% | 1.05x | 10.4 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | ONDO/USD | 0.14922 | 53.940 | 56.261 | +1.04% | +0.19% | 0.67x | 12.1 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04889 | 42.865 | 33.356 | +0.41% | +2.08% | 0.91x | 14.3 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRX/USD | 0.27831 | 39.108 | 49.305 | +0.31% | -0.07% | 0.01x | 1.3 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.09705 | 34.854 | 43.111 | +1.61% | -0.10% | 0.22x | 3.2 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | DCR/USD | 7.451 | 33.416 | 38.086 | +2.07% | +0.24% | 0.41x | 14.8 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 42/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | OP/USD | 0.05931 | 31.451 | 36.863 | +1.56% | -0.57% | 0.74x | 10.1 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 16/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | W/USD | 0.006183 | 26.854 | 29.145 | +1.00% | -0.24% | 0.89x | 17.8 | 2026-12-22T18:14:32.732457+00:00 | Not calibrated | WEAK 13/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.879 | 0.1048 | +0.27% | 0.81x |
| 2 | CC/USD | 83.634 | 0.08575 | +0.72% | 0.24x |
| 3 | ONDO/USD | 56.261 | 0.14922 | +0.19% | 0.67x |
| 4 | DGAI/USD | 56.177 | 0.72269 | -0.48% | 1.05x |
| 5 | TRX/USD | 49.305 | 0.27831 | -0.07% | 0.01x |
| 6 | CAP/USD | 43.111 | 0.09705 | -0.10% | 0.22x |
| 7 | DCR/USD | 38.086 | 7.451 | +0.24% | 0.41x |
| 8 | OP/USD | 36.863 | 0.05931 | -0.57% | 0.74x |
| 9 | STRK/USD | 33.356 | 0.04889 | +2.08% | 0.91x |
| 10 | W/USD | 29.145 | 0.006183 | -0.24% | 0.89x |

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

- Persisted scans: 5051; predictions: 49238; observations: 3051091.
- Matured sampled outcomes across 1/6/24/48h: 143943; gap abstentions: 49119. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1004 (sampled only; not a success-rate estimate).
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

**Writer:** 51132190893 · **Generation:** 5051 · **Legacy run:** 51132190893
**Main quote time:** 2026-12-22T18:14:41.093036+00:00 · **Legacy report time:** 2026-12-22T18:15:34.243880+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1048 | 91.36 | +0.27% | 0.81x | STRONG 71/100 | HIGH 68/100 | Watch |
| 2 | CC/USD | 0.08575 | 79.64 | +0.72% | 0.24x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | DGAI/USD | 0.72269 | 54.29 | -0.48% | 1.05x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | ONDO/USD ⭐ | 0.14922 | 53.94 | +0.19% | 0.67x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | STRK/USD | 0.04889 | 42.87 | +2.08% | 0.91x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 6 | TRX/USD | 0.27831 | 39.11 | -0.07% | 0.01x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CAP/USD | 0.09705 | 34.85 | -0.10% | 0.22x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | DCR/USD | 7.451 | 33.42 | +0.24% | 0.41x | WEAK 42/100 | EXTREME 88/100 | Do nothing |
| 9 | OP/USD | 0.05931 | 31.45 | -0.57% | 0.74x | WEAK 16/100 | EXTREME 94/100 | Do nothing |
| 10 | W/USD | 0.006183 | 26.85 | -0.24% | 0.89x | WEAK 13/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.14891 | 50.78 | +0.37% | 1.67x | 23347 | STRONG 80/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
