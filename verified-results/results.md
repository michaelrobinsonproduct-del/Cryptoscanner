# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T10:37:54.301936+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52502112247
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cca53960e7222a03a8cf029fc1601a2c7dc7e4f3 (atomic ledger/results publication)
**Ledger generation:** 5790 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.383 | 96.950 | 82.612 | +4.54% | -0.13% | 3.45x | 8.3 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09583 | 88.068 | 89.857 | +8.28% | +0.04% | 0.80x | 2.1 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3165 | 78.531 | 72.425 | +7.54% | +0.77% | 1.23x | 9.5 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.227 | 69.692 | 59.354 | +0.94% | -0.01% | 2.04x | 4.5 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | KMNO/USD | 0.01861 | 69.466 | 64.685 | +5.92% | +0.38% | 1.29x | 16.1 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003514 | 68.601 | 51.311 | +0.57% | +0.46% | 4.68x | 5.7 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003281 | 65.690 | 53.788 | +3.47% | +0.46% | 1.96x | 6.1 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00039695 | 63.409 | 65.369 | +6.77% | -0.73% | 1.17x | 23.4 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.10914 | 61.822 | 56.505 | +2.37% | +0.97% | 1.05x | 10.1 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEREBRO/USD | 0.02233 | 51.721 | 60.069 | +6.89% | -1.46% | 0.89x | 31.5 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | WEAK 21/100 | EXTREME 96/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.286083 | 44.165 | 41.785 | +0.63% | -0.05% | 1.26x | 0.3 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | WEAK 32/100 | HIGH 61/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.72115 | 42.139 | 41.046 | +0.42% | +0.11% | 1.05x | 10.5 | 2026-12-29T10:37:47.034891+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.857 | 0.09583 | +0.04% | 0.80x |
| 2 | VVV/USD | 82.612 | 38.383 | -0.13% | 3.45x |
| 3 | GRASS/USD | 72.425 | 0.3165 | +0.77% | 1.23x |
| 4 | AKE/USD | 65.369 | 0.00039695 | -0.73% | 1.17x |
| 5 | KMNO/USD | 64.685 | 0.01861 | +0.38% | 1.29x |
| 6 | ZEREBRO/USD | 60.069 | 0.02233 | -1.46% | 0.89x |
| 7 | NEAR/USD | 59.354 | 2.227 | -0.01% | 2.04x |
| 8 | ALGO/USD | 56.505 | 0.10914 | +0.97% | 1.05x |
| 9 | PENGU/USD | 53.788 | 0.003281 | +0.46% | 1.96x |
| 10 | PUMP/USD | 51.311 | 0.003514 | +0.46% | 4.68x |
| 11 | TRX/USD | 41.785 | 0.286083 | -0.05% | 1.26x |
| 12 | DGAI/USD | 41.046 | 0.72115 | +0.11% | 1.05x |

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

- Persisted scans: 5790; predictions: 55572; observations: 3496570.
- Matured sampled outcomes across 1/6/24/48h: 169152; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52502112247 · **Generation:** 5790 · **Legacy run:** 52502112247
**Main quote time:** 2026-12-29T10:37:54.301936+00:00 · **Legacy report time:** 2026-12-29T10:38:27.898327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.383 | 96.95 | -0.13% | 3.45x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.09583 | 88.07 | +0.04% | 0.80x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3165 | 78.53 | +0.77% | 1.23x | STRONG 84/100 | HIGH 67/100 | Watch |
| 4 | NEAR/USD | 2.227 | 69.69 | -0.01% | 2.04x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | KMNO/USD ⭐ | 0.01861 | 69.47 | +0.38% | 1.29x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 6 | PUMP/USD | 0.003514 | 68.60 | +0.46% | 4.68x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | PENGU/USD ⭐ | 0.003281 | 65.69 | +0.46% | 1.96x | STRONG 88/100 | HIGH 60/100 | Consider small entry |
| 8 | AKE/USD | 0.00039695 | 63.41 | -0.73% | 1.17x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 9 | ALGO/USD ⭐ | 0.10914 | 61.82 | +0.97% | 1.05x | STRONG 71/100 | HIGH 68/100 | Watch |
| 10 | ZEREBRO/USD | 0.02233 | 51.72 | -1.46% | 0.89x | WEAK 21/100 | EXTREME 96/100 | Do nothing |
| 11 | TRX/USD | 0.286083 | 44.17 | -0.05% | 1.26x | WEAK 32/100 | HIGH 61/100 | Do nothing |
| 12 | DGAI/USD | 0.72115 | 42.14 | +0.11% | 1.05x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KMNO/USD ⭐ | 0.0186 | 77.33 | +0.38% | 1.29x | 3882 | STRONG 84/100 | HIGH 67/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.00328 | 65.74 | +0.46% | 1.96x | 2128 | STRONG 88/100 | HIGH 60/100 | Consider small entry |
| 3 | GRASS/USD ⭐ | 0.3165 | 64.90 | +0.77% | 1.23x | 1205 | STRONG 77/100 | HIGH 67/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10914 | 62.54 | +0.97% | 1.05x | 7350 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** GRASS/USD, KMNO/USD, PENGU/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
