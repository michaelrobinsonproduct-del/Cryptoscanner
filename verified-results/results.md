# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T22:26:13.672835+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49171670647
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f5f54f575d56b7ad7353827449815b9e578eb49f (atomic ledger/results publication)
**Ledger generation:** 4046 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02803 | 76.527 | 76.089 | +9.75% | +0.76% | 0.67x | 3.6 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 2 | ETH/USD | 1466.75 | 71.725 | 58.790 | +0.63% | -0.41% | 4.81x | 1.3 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 719.71 | 70.469 | 58.941 | +0.80% | -0.69% | 6.08x | 3.3 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.42 | 69.708 | 79.333 | +3.59% | -0.13% | 0.10x | 1.6 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4907 | 65.692 | 57.545 | +0.71% | -0.43% | 2.03x | 4.8 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 57.3 | 57.299 | 56.702 | +0.37% | -0.49% | 1.30x | 1.7 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.276007 | 56.415 | 41.913 | +1.20% | -0.10% | 2.53x | 2.8 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7831 | 51.174 | 60.141 | +0.76% | -0.53% | 0.37x | 0.4 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.09368 | 48.245 | 47.779 | +1.22% | -0.24% | 1.17x | 5.3 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5522 | 47.449 | 48.406 | +2.62% | -0.58% | 1.19x | 3.6 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | DCR/USD | 9.542 | 43.767 | 34.447 | +0.74% | -0.04% | 1.95x | 3.1 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.608e-06 | 42.579 | 49.668 | +2.07% | -0.61% | 0.59x | 2.8 | 2026-12-13T22:26:05.073051+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 79.333 | 61.42 | -0.13% | 0.10x |
| 2 | XPL/USD | 76.089 | 0.02803 | +0.76% | 0.67x |
| 3 | XRP/USD | 60.141 | 0.7831 | -0.53% | 0.37x |
| 4 | ZEC/USD | 58.941 | 719.71 | -0.69% | 6.08x |
| 5 | ETH/USD | 58.790 | 1466.75 | -0.41% | 4.81x |
| 6 | NEAR/USD | 57.545 | 2.4907 | -0.43% | 2.03x |
| 7 | SOL/USD | 56.702 | 57.3 | -0.49% | 1.30x |
| 8 | PEPE/USD | 49.668 | 3.608e-06 | -0.61% | 0.59x |
| 9 | DOT/USD | 48.406 | 0.5522 | -0.58% | 1.19x |
| 10 | ALGO/USD | 47.779 | 0.09368 | -0.24% | 1.17x |
| 11 | TRX/USD | 41.913 | 0.276007 | -0.10% | 2.53x |
| 12 | DCR/USD | 34.447 | 9.542 | -0.04% | 1.95x |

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

- Persisted scans: 4046; predictions: 38780; observations: 2448048.
- Matured sampled outcomes across 1/6/24/48h: 114331; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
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

**Writer:** 49171670647 · **Generation:** 4046 · **Legacy run:** 49171670647
**Main quote time:** 2026-12-13T22:26:13.672835+00:00 · **Legacy report time:** 2026-12-13T22:27:03.416691+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD | 0.02803 | 76.53 | +0.76% | 0.67x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 2 | ETH/USD | 1466.75 | 71.73 | -0.41% | 4.81x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 719.71 | 70.47 | -0.69% | 6.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 61.42 | 69.71 | -0.13% | 0.10x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.4907 | 65.69 | -0.43% | 2.03x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 57.3 | 57.30 | -0.49% | 1.30x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.276007 | 56.42 | -0.10% | 2.53x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | XRP/USD | 0.7831 | 51.17 | -0.53% | 0.37x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ALGO/USD | 0.09368 | 48.24 | -0.24% | 1.17x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | DOT/USD | 0.5522 | 47.45 | -0.58% | 1.19x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | DCR/USD | 9.542 | 43.77 | -0.04% | 1.95x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 12 | PEPE/USD | 3.608e-06 | 42.58 | -0.61% | 0.59x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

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
