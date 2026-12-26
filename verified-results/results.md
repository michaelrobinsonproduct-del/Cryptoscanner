# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T14:12:14.294208+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51958476068
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1dfc999c6d5f196142bbb76f4cf64852ffeb1a7a (atomic ledger/results publication)
**Ledger generation:** 5480 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 179.0975 | 76.031 | 72.487 | +3.09% | +0.22% | 1.24x | 8.3 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 4.4121 | 72.622 | 60.420 | +9.87% | +0.78% | 1.83x | 33.0 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | CAP/USD | 0.108166 | 69.570 | 54.114 | +3.23% | +0.88% | 2.11x | 16.1 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00915 | 64.368 | 64.814 | +6.40% | -0.44% | 1.17x | 21.9 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | WEAK 32/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | VVV/USD | 33.196 | 44.097 | 46.618 | +2.32% | +0.82% | 0.34x | 9.4 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | CC/USD | 0.09014 | 43.907 | 45.226 | +1.61% | -0.44% | 1.09x | 8.9 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.71339 | 31.037 | 37.636 | +1.15% | -0.23% | 0.45x | 28.6 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | WEAK 11/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | DCR/USD | 7.651 | 29.587 | 30.325 | +0.60% | +0.07% | 0.89x | 9.2 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | AI/USD | 0.01211 | 29.421 | 38.087 | +1.59% | -0.33% | 0.30x | 8.3 | 2026-12-26T14:12:09.027306+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 72.487 | 179.0975 | +0.22% | 1.24x |
| 2 | FUN/USD | 64.814 | 0.00915 | -0.44% | 1.17x |
| 3 | PIEVERSE/USD | 60.420 | 4.4121 | +0.78% | 1.83x |
| 4 | CAP/USD | 54.114 | 0.108166 | +0.88% | 2.11x |
| 5 | VVV/USD | 46.618 | 33.196 | +0.82% | 0.34x |
| 6 | CC/USD | 45.226 | 0.09014 | -0.44% | 1.09x |
| 7 | AI/USD | 38.087 | 0.01211 | -0.33% | 0.30x |
| 8 | DGAI/USD | 37.636 | 0.71339 | -0.23% | 0.45x |
| 9 | DCR/USD | 30.325 | 7.651 | +0.07% | 0.89x |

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

- Persisted scans: 5480; predictions: 53077; observations: 3309248.
- Matured sampled outcomes across 1/6/24/48h: 159865; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51958476068 · **Generation:** 5480 · **Legacy run:** 51958476068
**Main quote time:** 2026-12-26T14:12:14.294208+00:00 · **Legacy report time:** 2026-12-26T14:12:42.411656+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 179.0975 | 76.03 | +0.22% | 1.24x | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 4.4121 | 72.62 | +0.78% | 1.83x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 3 | CAP/USD ⭐ | 0.108166 | 69.57 | +0.88% | 2.11x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 4 | FUN/USD | 0.00915 | 64.37 | -0.44% | 1.17x | WEAK 32/100 | EXTREME 92/100 | Do nothing |
| 5 | VVV/USD | 33.196 | 44.10 | +0.82% | 0.34x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 6 | CC/USD | 0.09014 | 43.91 | -0.44% | 1.09x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | DGAI/USD | 0.71339 | 31.04 | -0.23% | 0.45x | WEAK 11/100 | EXTREME 88/100 | Do nothing |
| 8 | DCR/USD | 7.651 | 29.59 | +0.07% | 0.89x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 9 | AI/USD | 0.01211 | 29.42 | -0.33% | 0.30x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.9103 | 74.44 | +0.22% | 1.24x | 10949 | STRONG 77/100 | HIGH 68/100 | Watch |
| 2 | CAP/USD ⭐ | 0.108084 | 72.63 | +0.88% | 2.11x | 8178 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 4.4121 | 63.30 | +0.78% | 1.83x | 1019 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TAO/USD, PIEVERSE/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
