# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T20:18:05.962230+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52604733014
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 543de4bce35e955ba36db412c0c92b61520adfb8 (atomic ledger/results publication)
**Ledger generation:** 5847 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11332 | 111.601 | 94.651 | +6.29% | +0.39% | 3.50x | 8.8 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.05911 | 82.010 | 84.777 | +8.46% | -0.27% | 0.86x | 13.5 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ZEC/USD | 847.68 | 73.995 | 79.136 | +3.75% | +0.52% | 0.23x | 4.2 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | GENIUS/USD | 0.2108 | 72.610 | 64.164 | +11.36% | -1.31% | 4.88x | 23.7 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.2564 | 63.966 | 68.712 | +2.28% | -0.23% | 0.64x | 4.4 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4245 | 61.062 | 68.168 | +4.90% | -1.24% | 0.91x | 5.6 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | RIVER/USD | 1.5643 | 58.240 | 61.910 | +11.08% | +0.01% | 0.63x | 32.6 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | ZRX/USD | 0.06552 | 52.973 | 60.885 | +8.03% | -0.32% | 0.37x | 33.6 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 21/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.003215 | 52.746 | 47.069 | +1.39% | -0.22% | 1.68x | 6.2 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.02984 | 47.989 | 51.307 | +3.11% | -0.10% | 0.72x | 3.4 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | WIF/USD | 0.1135 | 46.944 | 48.280 | +3.75% | +0.18% | 0.78x | 17.6 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286665 | 46.941 | 42.217 | +0.84% | +0.02% | 1.46x | 1.4 | 2026-12-29T20:17:57.813990+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.651 | 0.11332 | +0.39% | 3.50x |
| 2 | STRK/USD | 84.777 | 0.05911 | -0.27% | 0.86x |
| 3 | ZEC/USD | 79.136 | 847.68 | +0.52% | 0.23x |
| 4 | NEAR/USD | 68.712 | 2.2564 | -0.23% | 0.64x |
| 5 | PEARL/USD | 68.168 | 1.4245 | -1.24% | 0.91x |
| 6 | GENIUS/USD | 64.164 | 0.2108 | -1.31% | 4.88x |
| 7 | RIVER/USD | 61.910 | 1.5643 | +0.01% | 0.63x |
| 8 | ZRX/USD | 60.885 | 0.06552 | -0.32% | 0.37x |
| 9 | ZAMA/USD | 51.307 | 0.02984 | -0.10% | 0.72x |
| 10 | WIF/USD | 48.280 | 0.1135 | +0.18% | 0.78x |
| 11 | PENGU/USD | 47.069 | 0.003215 | -0.22% | 1.68x |
| 12 | TRX/USD | 42.217 | 0.286665 | +0.02% | 1.46x |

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

- Persisted scans: 5847; predictions: 56231; observations: 3531037.
- Matured sampled outcomes across 1/6/24/48h: 171225; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1152 (sampled only; not a success-rate estimate).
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

**Writer:** 52604733014 · **Generation:** 5847 · **Legacy run:** 52604733014
**Main quote time:** 2026-12-29T20:18:05.962230+00:00 · **Legacy report time:** 2026-12-29T20:18:36.987937+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11332 | 111.60 | +0.39% | 3.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.05911 | 82.01 | -0.27% | 0.86x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 3 | ZEC/USD | 847.68 | 74.00 | +0.52% | 0.23x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | GENIUS/USD | 0.2108 | 72.61 | -1.31% | 4.88x | MODERATE 56/100 | EXTREME 89/100 | Do nothing |
| 5 | NEAR/USD | 2.2564 | 63.97 | -0.23% | 0.64x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEARL/USD | 1.4245 | 61.06 | -1.24% | 0.91x | WEAK 36/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | RIVER/USD | 1.5643 | 58.24 | +0.01% | 0.63x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 8 | ZRX/USD | 0.06552 | 52.97 | -0.32% | 0.37x | WEAK 21/100 | EXTREME 93/100 | Do nothing |
| 9 | PENGU/USD | 0.003215 | 52.75 | -0.22% | 1.68x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 10 | ZAMA/USD | 0.02984 | 47.99 | -0.10% | 0.72x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 11 | WIF/USD | 0.1135 | 46.94 | +0.18% | 0.78x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 12 | TRX/USD | 0.286665 | 46.94 | +0.02% | 1.46x | MODERATE 58/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11331 | 95.05 | +0.39% | 3.50x | 11530 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
