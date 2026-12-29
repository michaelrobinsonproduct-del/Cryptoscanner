# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T17:23:34.471805+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52573381348
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0c8850bed098b7102f5d436507b60ed2e024a1a1 (atomic ledger/results publication)
**Ledger generation:** 5830 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 872.97 | 93.225 | 97.022 | +6.85% | +0.39% | 0.43x | 6.0 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.3093 | 84.533 | 83.809 | +4.67% | +1.16% | 0.49x | 7.8 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11224 | 82.806 | 85.695 | +5.28% | +0.68% | 0.37x | 1.8 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.0941 | 78.598 | 89.337 | +6.33% | -0.93% | 0.39x | 1.1 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ZAMA/USD | 0.03023 | 75.708 | 59.209 | +4.46% | +0.30% | 6.08x | 6.6 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | STRONG 93/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | STRK/USD | 0.05902 | 74.648 | 79.609 | +8.29% | -0.44% | 0.72x | 18.7 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | CAP/USD | 0.104512 | 73.674 | 58.133 | +4.73% | +0.11% | 2.90x | 16.4 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 8 | LTC/USD | 40.43 | 62.271 | 62.884 | +1.53% | +0.62% | 0.63x | 4.9 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003324 | 60.473 | 67.339 | +4.83% | -0.80% | 0.72x | 12.0 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | ZEREBRO/USD | 0.02255 | 59.969 | 62.618 | +7.95% | -0.27% | 0.87x | 26.6 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | WEAK 25/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | PIEVERSE/USD | 4.958 | 55.678 | 65.875 | +6.74% | -2.56% | 1.26x | 23.3 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.286552 | 55.139 | 42.734 | +0.80% | +0.11% | 2.18x | 0.7 | 2026-12-29T17:23:28.099356+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.022 | 872.97 | +0.39% | 0.43x |
| 2 | CC/USD | 89.337 | 0.0941 | -0.93% | 0.39x |
| 3 | ALGO/USD | 85.695 | 0.11224 | +0.68% | 0.37x |
| 4 | NEAR/USD | 83.809 | 2.3093 | +1.16% | 0.49x |
| 5 | STRK/USD | 79.609 | 0.05902 | -0.44% | 0.72x |
| 6 | PENGU/USD | 67.339 | 0.003324 | -0.80% | 0.72x |
| 7 | PIEVERSE/USD | 65.875 | 4.958 | -2.56% | 1.26x |
| 8 | LTC/USD | 62.884 | 40.43 | +0.62% | 0.63x |
| 9 | ZEREBRO/USD | 62.618 | 0.02255 | -0.27% | 0.87x |
| 10 | ZAMA/USD | 59.209 | 0.03023 | +0.30% | 6.08x |
| 11 | CAP/USD | 58.133 | 0.104512 | +0.11% | 2.90x |
| 12 | TRX/USD | 42.734 | 0.286552 | +0.11% | 2.18x |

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

- Persisted scans: 5830; predictions: 56031; observations: 3520760.
- Matured sampled outcomes across 1/6/24/48h: 170594; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52573381348 · **Generation:** 5830 · **Legacy run:** 52573381348
**Main quote time:** 2026-12-29T17:23:34.471805+00:00 · **Legacy report time:** 2026-12-29T17:24:08.056987+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 872.97 | 93.22 | +0.39% | 0.43x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD | 2.3093 | 84.53 | +1.16% | 0.49x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | ALGO/USD | 0.11224 | 82.81 | +0.68% | 0.37x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.0941 | 78.60 | -0.93% | 0.39x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | ZAMA/USD ⭐ | 0.03023 | 75.71 | +0.30% | 6.08x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | STRK/USD | 0.05902 | 74.65 | -0.44% | 0.72x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 7 | CAP/USD ⭐ | 0.104512 | 73.67 | +0.11% | 2.90x | STRONG 87/100 | HIGH 66/100 | Watch |
| 8 | LTC/USD | 40.43 | 62.27 | +0.62% | 0.63x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | PENGU/USD | 0.003324 | 60.47 | -0.80% | 0.72x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | ZEREBRO/USD | 0.02255 | 59.97 | -0.27% | 0.87x | WEAK 25/100 | EXTREME 92/100 | Do nothing |
| 11 | PIEVERSE/USD | 4.958 | 55.68 | -2.56% | 1.26x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | TRX/USD | 0.286552 | 55.14 | +0.11% | 2.18x | STRONG 73/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.104548 | 85.66 | +0.11% | 2.90x | 4791 | STRONG 98/100 | HIGH 60/100 | Watch |
| 2 | ZAMA/USD ⭐ | 0.03023 | 75.36 | +0.30% | 6.08x | 2121 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ZAMA/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
