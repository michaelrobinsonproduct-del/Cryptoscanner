# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T16:20:14.462085+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52789266857
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0598bbbde99b8fa3a58f732141e26f4c6f6dff90 (atomic ledger/results publication)
**Ledger generation:** 5961 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.7444 | 93.353 | 86.134 | +5.13% | -1.56% | 5.19x | 9.5 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | STRONG 77/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | CC/USD | 0.09581 | 92.896 | 98.475 | +6.95% | -1.02% | 0.95x | 2.1 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.336 | 86.814 | 84.750 | +6.23% | +0.00% | 1.21x | 8.6 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04201 | 82.815 | 74.392 | +2.94% | -1.32% | 3.34x | 2.4 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 934.78 | 82.755 | 94.272 | +8.09% | -1.47% | 0.58x | 11.5 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003495 | 81.332 | 88.228 | +6.65% | -0.85% | 0.74x | 8.6 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.4139 | 81.136 | 92.958 | +5.90% | -0.97% | 0.30x | 6.6 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11956 | 79.377 | 85.608 | +5.21% | +0.47% | 0.14x | 11.7 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1570.6 | 60.240 | 69.725 | +2.24% | -0.41% | 0.26x | 1.9 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LINK/USD | 7.42987 | 60.169 | 52.762 | +0.37% | -0.58% | 2.03x | 7.0 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1233 | 59.950 | 69.622 | +5.57% | -1.60% | 0.83x | 16.2 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 12 | BCH/USD | 182.95 | 59.465 | 49.221 | +2.29% | -0.55% | 2.30x | 3.8 | 2026-12-30T16:20:08.691094+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.475 | 0.09581 | -1.02% | 0.95x |
| 2 | ZEC/USD | 94.272 | 934.78 | -1.47% | 0.58x |
| 3 | NEAR/USD | 92.958 | 2.4139 | -0.97% | 0.30x |
| 4 | PENGU/USD | 88.228 | 0.003495 | -0.85% | 0.74x |
| 5 | UNI/USD | 86.134 | 4.7444 | -1.56% | 5.19x |
| 6 | ALGO/USD | 85.608 | 0.11956 | +0.47% | 0.14x |
| 7 | LIGHTER/USD | 84.750 | 2.336 | +0.00% | 1.21x |
| 8 | NIGHT/USD | 74.392 | 0.04201 | -1.32% | 3.34x |
| 9 | ETH/USD | 69.725 | 1570.6 | -0.41% | 0.26x |
| 10 | ENA/USD | 69.622 | 0.1233 | -1.60% | 0.83x |
| 11 | LINK/USD | 52.762 | 7.42987 | -0.58% | 2.03x |
| 12 | BCH/USD | 49.221 | 182.95 | -0.55% | 2.30x |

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

- Persisted scans: 5961; predictions: 57562; observations: 3599933.
- Matured sampled outcomes across 1/6/24/48h: 175593; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52789266857 · **Generation:** 5961 · **Legacy run:** 52789266857
**Main quote time:** 2026-12-30T16:20:14.462085+00:00 · **Legacy report time:** 2026-12-30T16:20:58.555231+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.7444 | 93.35 | -1.56% | 5.19x | STRONG 77/100 | HIGH 65/100 | Do nothing |
| 2 | CC/USD | 0.09581 | 92.90 | -1.02% | 0.95x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 3 | LIGHTER/USD | 2.336 | 86.81 | +0.00% | 1.21x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD | 0.04201 | 82.81 | -1.32% | 3.34x | STRONG 71/100 | HIGH 65/100 | Do nothing |
| 5 | ZEC/USD | 934.78 | 82.76 | -1.47% | 0.58x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 6 | PENGU/USD | 0.003495 | 81.33 | -0.85% | 0.74x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.4139 | 81.14 | -0.97% | 0.30x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | ALGO/USD | 0.11956 | 79.38 | +0.47% | 0.14x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1570.6 | 60.24 | -0.41% | 0.26x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | LINK/USD | 7.42987 | 60.17 | -0.58% | 2.03x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | ENA/USD | 0.1233 | 59.95 | -1.60% | 0.83x | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing |
| 12 | BCH/USD | 182.95 | 59.47 | -0.55% | 2.30x | MODERATE 60/100 | HIGH 66/100 | Watch |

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
