# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T19:58:58.425678+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52601209966
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 71f3cec32cec2403dc7aa74e1081988b525b36df (atomic ledger/results publication)
**Ledger generation:** 5845 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.432 | 94.299 | 72.302 | +5.45% | +1.40% | 5.61x | 4.9 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.0591 | 94.279 | 85.173 | +8.44% | -1.18% | 3.15x | 11.8 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11295 | 92.265 | 92.642 | +5.95% | +0.15% | 0.89x | 8.0 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.9984 | 86.651 | 69.036 | +7.61% | +0.52% | 28.63x | 16.9 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | RIVER/USD | 1.5665 | 68.529 | 65.747 | +11.23% | +0.98% | 0.79x | 24.9 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | ZEC/USD | 844.25 | 67.438 | 76.662 | +3.33% | -0.04% | 0.10x | 3.3 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2601 | 67.132 | 69.005 | +2.44% | +0.07% | 0.78x | 6.2 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.02987 | 62.949 | 52.025 | +3.21% | +0.34% | 1.92x | 3.4 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ZRX/USD | 0.06571 | 57.831 | 67.056 | +8.34% | -0.17% | 0.16x | 21.3 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | WIF/USD | 0.1135 | 48.141 | 48.270 | +3.75% | +0.53% | 0.72x | 17.6 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003225 | 46.621 | 49.106 | +1.70% | +0.56% | 0.47x | 6.2 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ANTS/USD | 0.4689 | 44.689 | 50.267 | +3.37% | -0.32% | 0.60x | 8.5 | 2026-12-29T19:58:52.031592+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.642 | 0.11295 | +0.15% | 0.89x |
| 2 | STRK/USD | 85.173 | 0.0591 | -1.18% | 3.15x |
| 3 | ZEC/USD | 76.662 | 844.25 | -0.04% | 0.10x |
| 4 | PEARL/USD | 72.302 | 1.432 | +1.40% | 5.61x |
| 5 | PIEVERSE/USD | 69.036 | 4.9984 | +0.52% | 28.63x |
| 6 | NEAR/USD | 69.005 | 2.2601 | +0.07% | 0.78x |
| 7 | ZRX/USD | 67.056 | 0.06571 | -0.17% | 0.16x |
| 8 | RIVER/USD | 65.747 | 1.5665 | +0.98% | 0.79x |
| 9 | ZAMA/USD | 52.025 | 0.02987 | +0.34% | 1.92x |
| 10 | ANTS/USD | 50.267 | 0.4689 | -0.32% | 0.60x |
| 11 | PENGU/USD | 49.106 | 0.003225 | +0.56% | 0.47x |
| 12 | WIF/USD | 48.270 | 0.1135 | +0.53% | 0.72x |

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

- Persisted scans: 5845; predictions: 56207; observations: 3529829.
- Matured sampled outcomes across 1/6/24/48h: 171152; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1150 (sampled only; not a success-rate estimate).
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

**Writer:** 52601209966 · **Generation:** 5845 · **Legacy run:** 52601209966
**Main quote time:** 2026-12-29T19:58:58.425678+00:00 · **Legacy report time:** 2026-12-29T19:59:41.879595+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.432 | 94.30 | +1.40% | 5.61x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | STRK/USD | 0.0591 | 94.28 | -1.18% | 3.15x | STRONG 72/100 | VERY_HIGH 71/100 | Watch |
| 3 | ALGO/USD | 0.11295 | 92.27 | +0.15% | 0.89x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 4.9984 | 86.65 | +0.52% | 28.63x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | RIVER/USD | 1.5665 | 68.53 | +0.98% | 0.79x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 6 | ZEC/USD | 844.25 | 67.44 | -0.04% | 0.10x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.2601 | 67.13 | +0.07% | 0.78x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | ZAMA/USD ⭐ | 0.02987 | 62.95 | +0.34% | 1.92x | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 9 | ZRX/USD | 0.06571 | 57.83 | -0.17% | 0.16x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 10 | WIF/USD | 0.1135 | 48.14 | +0.53% | 0.72x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 11 | PENGU/USD | 0.003225 | 46.62 | +0.56% | 0.47x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | ANTS/USD | 0.4689 | 44.69 | -0.32% | 0.60x | WEAK 27/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4365 | 99.78 | +1.40% | 5.61x | 12531 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | GRASS/USD | 0.3357 | 77.15 | +0.18% | 1.89x | 2750 | MODERATE 69/100 | HIGH 66/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.02982 | 71.39 | +0.34% | 1.92x | 2542 | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 4 | PIEVERSE/USD ⭐ | 4.9798 | 70.92 | +0.52% | 28.63x | 1425 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 5 | GENIUS/USD | 0.2136 | 62.81 | +1.14% | 1.57x | 1024 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PEARL/USD, PIEVERSE/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
