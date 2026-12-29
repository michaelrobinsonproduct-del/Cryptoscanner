# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T23:54:09.453603+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52640133927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5634586fcbfad80a444b972699420072fdefc50f (atomic ledger/results publication)
**Ledger generation:** 5868 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05858 | 94.782 | 82.049 | +7.49% | +0.14% | 2.20x | 17.1 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11324 | 88.394 | 95.442 | +6.22% | +0.20% | 0.19x | 6.2 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 863.93 | 85.361 | 93.094 | +5.74% | +0.06% | 0.20x | 4.2 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZRX/USD | 0.06561 | 67.322 | 66.295 | +8.18% | -0.62% | 1.41x | 22.9 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003285 | 66.408 | 63.642 | +3.60% | +0.21% | 1.17x | 6.1 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2745 | 64.810 | 74.911 | +3.10% | -0.54% | 0.26x | 3.5 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4031 | 60.550 | 57.279 | +3.32% | +0.00% | 1.33x | 6.4 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRX/USD | 0.286077 | 56.983 | 41.645 | +0.63% | +0.07% | 7.02x | 0.0 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.08935 | 52.209 | 54.469 | +0.96% | +0.65% | 0.45x | 1.1 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 395.89 | 46.849 | 46.196 | +0.68% | +0.01% | 1.06x | 5.3 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DEEP/USD | 0.009802 | 46.674 | 48.018 | +2.82% | -0.31% | 1.02x | 5.1 | 2026-12-29T23:54:01.597741+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.442 | 0.11324 | +0.20% | 0.19x |
| 2 | ZEC/USD | 93.094 | 863.93 | +0.06% | 0.20x |
| 3 | STRK/USD | 82.049 | 0.05858 | +0.14% | 2.20x |
| 4 | NEAR/USD | 74.911 | 2.2745 | -0.54% | 0.26x |
| 5 | ZRX/USD | 66.295 | 0.06561 | -0.62% | 1.41x |
| 6 | PENGU/USD | 63.642 | 0.003285 | +0.21% | 1.17x |
| 7 | PEARL/USD | 57.279 | 1.4031 | +0.00% | 1.33x |
| 8 | CC/USD | 54.469 | 0.08935 | +0.65% | 0.45x |
| 9 | DEEP/USD | 48.018 | 0.009802 | -0.31% | 1.02x |
| 10 | XMR/USD | 46.196 | 395.89 | +0.01% | 1.06x |
| 11 | TRX/USD | 41.645 | 0.286077 | +0.07% | 7.02x |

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

- Persisted scans: 5868; predictions: 56455; observations: 3543733.
- Matured sampled outcomes across 1/6/24/48h: 172029; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52640133927 · **Generation:** 5868 · **Legacy run:** 52640133927
**Main quote time:** 2026-12-29T23:54:09.453603+00:00 · **Legacy report time:** 2026-12-29T23:54:54.558984+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05858 | 94.78 | +0.14% | 2.20x | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.11324 | 88.39 | +0.20% | 0.19x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 863.93 | 85.36 | +0.06% | 0.20x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZRX/USD | 0.06561 | 67.32 | -0.62% | 1.41x | WEAK 44/100 | VERY_HIGH 78/100 | Watch |
| 5 | PENGU/USD ⭐ | 0.003285 | 66.41 | +0.21% | 1.17x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD | 2.2745 | 64.81 | -0.54% | 0.26x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | PEARL/USD | 1.4031 | 60.55 | +0.00% | 1.33x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 8 | TRX/USD | 0.286077 | 56.98 | +0.07% | 7.02x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | CC/USD | 0.08935 | 52.21 | +0.65% | 0.45x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 395.89 | 46.85 | +0.01% | 1.06x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | DEEP/USD | 0.009802 | 46.67 | -0.31% | 1.02x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05858 | 84.55 | +0.14% | 2.20x | 10106 | STRONG 92/100 | HIGH 61/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003288 | 77.34 | +0.21% | 1.17x | 7848 | STRONG 84/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
