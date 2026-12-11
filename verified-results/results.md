# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T16:25:47.697573+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48823641977
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4775261bf80278f0c617fcdc3b5046335ecc5968 (atomic ledger/results publication)
**Ledger generation:** 3810 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10264 | 102.621 | 94.205 | +6.30% | +1.73% | 0.97x | 9.7 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LTC/USD | 37.86 | 89.370 | 89.232 | +5.08% | -0.50% | 1.26x | 2.6 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.07984 | 76.126 | 72.891 | +6.70% | +1.46% | 0.59x | 20.2 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.6338 | 75.416 | 66.816 | +5.75% | +0.97% | 1.37x | 13.4 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025124 | 69.992 | 73.943 | +8.25% | -0.74% | 0.98x | 4.0 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | XLM/USD | 0.12094 | 64.012 | 67.796 | +3.11% | +0.17% | 0.54x | 4.1 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.3336 | 63.168 | 76.635 | +9.77% | -1.53% | 0.42x | 18.1 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07042 | 56.178 | 49.135 | +2.76% | -0.14% | 1.78x | 7.1 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5759 | 55.036 | 61.129 | +1.00% | +0.12% | 0.33x | 1.7 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5504 | 48.988 | 55.889 | +3.25% | -0.43% | 0.53x | 1.8 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.641 | 45.790 | 41.184 | +1.04% | -0.04% | 1.48x | 5.3 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 12 | BCH/USD | 184.47 | 44.399 | 42.361 | +1.51% | +0.89% | 0.76x | 7.1 | 2026-12-11T16:25:41.318967+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.205 | 0.10264 | +1.73% | 0.97x |
| 2 | LTC/USD | 89.232 | 37.86 | -0.50% | 1.26x |
| 3 | GRASS/USD | 76.635 | 0.3336 | -1.53% | 0.42x |
| 4 | SENT/USD | 73.943 | 0.025124 | -0.74% | 0.98x |
| 5 | TRUST/USD | 72.891 | 0.07984 | +1.46% | 0.59x |
| 6 | XLM/USD | 67.796 | 0.12094 | +0.17% | 0.54x |
| 7 | PIEVERSE/USD | 66.816 | 4.6338 | +0.97% | 1.37x |
| 8 | SUI/USD | 61.129 | 0.5759 | +0.12% | 0.33x |
| 9 | DOT/USD | 55.889 | 0.5504 | -0.43% | 0.53x |
| 10 | CC/USD | 49.135 | 0.07042 | -0.14% | 1.78x |
| 11 | BCH/USD | 42.361 | 184.47 | +0.89% | 0.76x |
| 12 | AVAX/USD | 41.184 | 5.641 | -0.04% | 1.48x |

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

- Persisted scans: 3810; predictions: 35971; observations: 2306136.
- Matured sampled outcomes across 1/6/24/48h: 103051; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 704 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48823641977 · **Generation:** 3810 · **Legacy run:** 48823641977
**Main quote time:** 2026-12-11T16:25:47.697573+00:00 · **Legacy report time:** 2026-12-11T16:26:38.609310+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10264 | 102.62 | +1.73% | 0.97x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD | 37.86 | 89.37 | -0.50% | 1.26x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | TRUST/USD | 0.07984 | 76.13 | +1.46% | 0.59x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 4.6338 | 75.42 | +0.97% | 1.37x | STRONG 88/100 | HIGH 66/100 | Watch |
| 5 | SENT/USD | 0.025124 | 69.99 | -0.74% | 0.98x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 6 | XLM/USD | 0.12094 | 64.01 | +0.17% | 0.54x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 7 | GRASS/USD | 0.3336 | 63.17 | -1.53% | 0.42x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 8 | CC/USD | 0.07042 | 56.18 | -0.14% | 1.78x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 9 | SUI/USD | 0.5759 | 55.04 | +0.12% | 0.33x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5504 | 48.99 | -0.43% | 0.53x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | AVAX/USD | 5.641 | 45.79 | -0.04% | 1.48x | WEAK 43/100 | HIGH 66/100 | Watch |
| 12 | BCH/USD | 184.47 | 44.40 | +0.89% | 0.76x | MODERATE 52/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.0961 | 79.09 | +0.42% | 4.91x | 2767 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 2 | PONS/USD | 0.119 | 77.81 | +1.53% | 1.61x | 4304 | MODERATE 69/100 | EXTREME 89/100 | Do nothing |
| 3 | FUN/USD | 0.0104 | 71.75 | +0.39% | 1.42x | 2455 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 4 | ATOM/USD | 1.0349 | 68.17 | +1.08% | 1.25x | 1836 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 4.6338 | 68.08 | +0.97% | 1.37x | 1648 | STRONG 84/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
