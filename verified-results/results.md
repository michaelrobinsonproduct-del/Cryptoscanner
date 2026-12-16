# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T17:35:49.211408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49859752871
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b075dd00a6efa43535be28627655b105ecbd35a0 (atomic ledger/results publication)
**Ledger generation:** 4405 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 145.6011 | 64.796 | 56.693 | +0.82% | -1.38% | 2.87x | 8.2 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | VVV/USD | 23.701 | 57.192 | 64.447 | +2.97% | -0.27% | 0.41x | 10.1 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | PEPE/USD | 3.526e-06 | 56.045 | 57.610 | +2.00% | -0.09% | 0.89x | 2.8 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | WLD/USD | 0.1944 | 54.321 | 58.086 | +4.40% | +0.21% | 0.52x | 10.3 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.27 | 49.681 | 56.905 | +0.39% | -0.06% | 0.31x | 1.6 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | FARTCOIN/USD | 0.05932 | 48.489 | 46.647 | +1.99% | -0.57% | 1.47x | 10.1 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7804 | 48.019 | 54.921 | +2.96% | +0.12% | 0.25x | 2.6 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | WIF/USD | 0.102 | 36.708 | 41.597 | +2.82% | -0.39% | 0.70x | 19.6 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | OP/USD | 0.06038 | 31.383 | 32.756 | +0.43% | -1.29% | 1.51x | 5.0 | 2026-12-16T17:35:43.357851+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 64.447 | 23.701 | -0.27% | 0.41x |
| 2 | WLD/USD | 58.086 | 0.1944 | +0.21% | 0.52x |
| 3 | PEPE/USD | 57.610 | 3.526e-06 | -0.09% | 0.89x |
| 4 | HYPE/USD | 56.905 | 62.27 | -0.06% | 0.31x |
| 5 | TAO/USD | 56.693 | 145.6011 | -1.38% | 2.87x |
| 6 | TRUMP/USD | 54.921 | 0.7804 | +0.12% | 0.25x |
| 7 | FARTCOIN/USD | 46.647 | 0.05932 | -0.57% | 1.47x |
| 8 | WIF/USD | 41.597 | 0.102 | -0.39% | 0.70x |
| 9 | OP/USD | 32.756 | 0.06038 | -1.29% | 1.51x |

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

- Persisted scans: 4405; predictions: 42745; observations: 2663058.
- Matured sampled outcomes across 1/6/24/48h: 125764; gap abstentions: 40135. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49859752871 · **Generation:** 4405 · **Legacy run:** 49859752871
**Main quote time:** 2026-12-16T17:35:49.211408+00:00 · **Legacy report time:** 2026-12-16T17:36:21.512706+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 145.6011 | 64.80 | -1.38% | 2.87x | MODERATE 62/100 | HIGH 65/100 | Do nothing |
| 2 | VVV/USD | 23.701 | 57.19 | -0.27% | 0.41x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | PEPE/USD | 3.526e-06 | 56.05 | -0.09% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | WLD/USD | 0.1944 | 54.32 | +0.21% | 0.52x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 5 | HYPE/USD | 62.27 | 49.68 | -0.06% | 0.31x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | FARTCOIN/USD | 0.05932 | 48.49 | -0.57% | 1.47x | WEAK 39/100 | HIGH 67/100 | Watch |
| 7 | TRUMP/USD | 0.7804 | 48.02 | +0.12% | 0.25x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 8 | WIF/USD | 0.102 | 36.71 | -0.39% | 0.70x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 9 | OP/USD | 0.06038 | 31.38 | -1.29% | 1.51x | WEAK 36/100 | VERY_HIGH 70/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
