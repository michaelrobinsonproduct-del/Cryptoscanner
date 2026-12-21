# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T10:13:44.295445+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50776353199
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2794d13a02ee87d30fb64e0d97561100c410a8bd (atomic ledger/results publication)
**Ledger generation:** 4871 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08549 | 69.293 | 67.233 | +6.98% | -0.86% | 1.64x | 24.6 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8838 | 62.301 | 46.771 | +3.08% | +0.11% | 2.86x | 16.5 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04575 | 56.098 | 45.366 | +2.62% | +0.31% | 1.92x | 8.8 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DRIFT/USD | 0.006251 | 47.801 | 63.730 | +5.93% | -1.58% | 0.20x | 17.6 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | WEAK 24/100 | EXTREME 98/100 | Do nothing | WATCH |
| 5 | UNI/USD | 4.4319 | 41.429 | 41.256 | +0.55% | +0.09% | 0.97x | 5.6 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 6 | INJ/USD | 4.955 | 32.700 | 39.664 | +1.12% | -0.18% | 0.39x | 8.1 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | AUD/USD | 0.64818 | 29.747 | 38.639 | +0.28% | +0.05% | 0.09x | 0.6 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DCR/USD | 7.462 | 20.105 | 27.991 | +0.26% | +0.04% | 0.19x | 10.7 | 2026-12-21T10:13:40.379894+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 67.233 | 0.08549 | -0.86% | 1.64x |
| 2 | DRIFT/USD | 63.730 | 0.006251 | -1.58% | 0.20x |
| 3 | PIEVERSE/USD | 46.771 | 3.8838 | +0.11% | 2.86x |
| 4 | SKY/USD | 45.366 | 0.04575 | +0.31% | 1.92x |
| 5 | UNI/USD | 41.256 | 4.4319 | +0.09% | 0.97x |
| 6 | INJ/USD | 39.664 | 4.955 | -0.18% | 0.39x |
| 7 | AUD/USD | 38.639 | 0.64818 | +0.05% | 0.09x |
| 8 | DCR/USD | 27.991 | 7.462 | +0.04% | 0.19x |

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

- Persisted scans: 4871; predictions: 47738; observations: 2943204.
- Matured sampled outcomes across 1/6/24/48h: 140821; gap abstentions: 47161. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50776353199 · **Generation:** 4871 · **Legacy run:** 50776353199
**Main quote time:** 2026-12-21T10:13:44.295445+00:00 · **Legacy report time:** 2026-12-21T10:14:17.329322+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.08549 | 69.29 | -0.86% | 1.64x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8838 | 62.30 | +0.11% | 2.86x | STRONG 81/100 | HIGH 66/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04575 | 56.10 | +0.31% | 1.92x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 4 | DRIFT/USD | 0.006251 | 47.80 | -1.58% | 0.20x | WEAK 24/100 | EXTREME 98/100 | Do nothing |
| 5 | UNI/USD | 4.4319 | 41.43 | +0.09% | 0.97x | WEAK 41/100 | HIGH 62/100 | Watch |
| 6 | INJ/USD | 4.955 | 32.70 | -0.18% | 0.39x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | AUD/USD | 0.64818 | 29.75 | +0.05% | 0.09x | WEAK 35/100 | VERY_HIGH 70/100 | Watch |
| 8 | DCR/USD | 7.462 | 20.11 | +0.04% | 0.19x | WEAK 25/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.888 | 70.12 | +0.11% | 2.86x | 2951 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04575 | 57.30 | +0.31% | 1.92x | 2220 | STRONG 84/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** PIEVERSE/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
