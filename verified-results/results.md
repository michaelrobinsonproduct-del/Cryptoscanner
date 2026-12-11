# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T07:55:16.147299+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48739518967
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bebfaeae506562b81ccb5623d9ebeaab95f80e7f (atomic ledger/results publication)
**Ledger generation:** 3773 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1014 | 93.021 | 85.155 | +5.01% | +0.79% | 1.39x | 9.9 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 36.19 | 69.525 | 56.726 | +0.44% | -0.44% | 8.10x | 2.8 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | RIVER/USD | 0.7048 | 69.025 | 65.412 | +9.12% | -1.34% | 2.03x | 21.3 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | XLM/USD | 0.12144 | 68.816 | 76.310 | +3.54% | -0.07% | 0.29x | 3.9 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | GBP/USD | 1.29428 | 64.653 | 56.785 | +0.30% | +0.06% | 1.75x | 0.6 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CAP/USD | 0.102994 | 60.230 | 54.084 | +2.68% | +0.34% | 1.44x | 7.5 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PAXG/USD | 3673.56 | 57.607 | 41.567 | +0.68% | +0.21% | 5.72x | 2.1 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AUD/USD | 0.65127 | 52.810 | 39.293 | +0.35% | -0.01% | 2.35x | 1.7 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SENT/USD | 0.023855 | 44.682 | 46.122 | +2.78% | +0.24% | 0.74x | 8.4 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XMR/USD | 345.74 | 43.525 | 49.585 | +0.66% | -0.85% | 0.82x | 13.6 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4787 | 41.685 | 38.930 | +0.87% | +0.48% | 1.03x | 0.7 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 12 | AKE/USD | 0.00054048 | 34.359 | 24.367 | +1.50% | -0.93% | 2.46x | 35.4 | 2026-12-11T07:55:08.356200+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 85.155 | 0.1014 | +0.79% | 1.39x |
| 2 | XLM/USD | 76.310 | 0.12144 | -0.07% | 0.29x |
| 3 | RIVER/USD | 65.412 | 0.7048 | -1.34% | 2.03x |
| 4 | GBP/USD | 56.785 | 1.29428 | +0.06% | 1.75x |
| 5 | LTC/USD | 56.726 | 36.19 | -0.44% | 8.10x |
| 6 | CAP/USD | 54.084 | 0.102994 | +0.34% | 1.44x |
| 7 | XMR/USD | 49.585 | 345.74 | -0.85% | 0.82x |
| 8 | SENT/USD | 46.122 | 0.023855 | +0.24% | 0.74x |
| 9 | PAXG/USD | 41.567 | 3673.56 | +0.21% | 5.72x |
| 10 | AUD/USD | 39.293 | 0.65127 | -0.01% | 2.35x |
| 11 | PEARL/USD | 38.930 | 1.4787 | +0.48% | 1.03x |
| 12 | AKE/USD | 24.367 | 0.00054048 | -0.93% | 2.46x |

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

- Persisted scans: 3773; predictions: 35527; observations: 2284045.
- Matured sampled outcomes across 1/6/24/48h: 101169; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 689 (sampled only; not a success-rate estimate).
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

**Writer:** 48739518967 · **Generation:** 3773 · **Legacy run:** 48739518967
**Main quote time:** 2026-12-11T07:55:16.147299+00:00 · **Legacy report time:** 2026-12-11T07:55:59.755981+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1014 | 93.02 | +0.79% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD | 36.19 | 69.53 | -0.44% | 8.10x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | RIVER/USD | 0.7048 | 69.02 | -1.34% | 2.03x | MODERATE 55/100 | EXTREME 89/100 | Do nothing |
| 4 | XLM/USD | 0.12144 | 68.82 | -0.07% | 0.29x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | GBP/USD ⭐ | 1.29428 | 64.65 | +0.06% | 1.75x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | CAP/USD ⭐ | 0.102994 | 60.23 | +0.34% | 1.44x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | PAXG/USD ⭐ | 3673.56 | 57.61 | +0.21% | 5.72x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | AUD/USD | 0.65127 | 52.81 | -0.01% | 2.35x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | SENT/USD | 0.023855 | 44.68 | +0.24% | 0.74x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 10 | XMR/USD | 345.74 | 43.52 | -0.85% | 0.82x | WEAK 22/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | PEARL/USD | 1.4787 | 41.68 | +0.48% | 1.03x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 12 | AKE/USD | 0.00054048 | 34.36 | -0.93% | 2.46x | WEAK 32/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10124 | 88.93 | +0.79% | 1.39x | 15821 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | CAP/USD ⭐ | 0.103017 | 65.63 | +0.34% | 1.44x | 9213 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | GBP/USD ⭐ | 1.29425 | 57.54 | +0.06% | 1.75x | 25896 | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | PAXG/USD ⭐ | 3672.23 | 53.01 | +0.21% | 5.72x | 2208 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, GBP/USD, CAP/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
