# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T17:52:08.628994+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49352517751
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b18885294f42a511ac94b0c3f226a8afac259fbd (atomic ledger/results publication)
**Ledger generation:** 4140 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.03933 | 88.976 | 75.787 | +9.34% | +0.41% | 2.12x | 2.5 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | STRONG 99/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00746 | 86.881 | 79.147 | +10.36% | +0.95% | 1.30x | 13.4 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 150.8813 | 81.337 | 64.790 | +1.76% | +0.31% | 2.93x | 5.1 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | FIGHT/USD | 0.04217 | 75.203 | 66.532 | +11.50% | +0.43% | 1.65x | 23.8 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04 | 60.353 | 57.384 | +4.14% | +0.79% | 0.90x | 20.0 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.27 | 56.512 | 61.931 | +1.33% | +0.24% | 0.34x | 4.8 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7668 | 42.793 | 52.465 | +4.65% | -0.89% | 0.48x | 27.5 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | WEAK 16/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | XDC/USD | 0.02451 | 39.484 | 38.888 | +2.42% | -0.41% | 1.26x | 20.4 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07032 | 38.451 | 35.777 | +0.27% | -0.40% | 1.47x | 1.4 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ENA/USD | 0.101 | 34.391 | 37.882 | +0.30% | +0.30% | 0.50x | 9.9 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.277808 | 33.611 | 41.040 | +0.58% | -0.05% | 0.28x | 1.0 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ARB/USD | 0.1006 | 29.383 | 38.581 | +1.93% | +0.10% | 0.03x | 19.9 | 2026-12-14T17:52:01.830249+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.147 | 0.00746 | +0.95% | 1.30x |
| 2 | SAPIEN/USD | 75.787 | 0.03933 | +0.41% | 2.12x |
| 3 | FIGHT/USD | 66.532 | 0.04217 | +0.43% | 1.65x |
| 4 | TAO/USD | 64.790 | 150.8813 | +0.31% | 2.93x |
| 5 | HYPE/USD | 61.931 | 62.27 | +0.24% | 0.34x |
| 6 | STRK/USD | 57.384 | 0.04 | +0.79% | 0.90x |
| 7 | TRUMP/USD | 52.465 | 0.7668 | -0.89% | 0.48x |
| 8 | TRX/USD | 41.040 | 0.277808 | -0.05% | 0.28x |
| 9 | XDC/USD | 38.888 | 0.02451 | -0.41% | 1.26x |
| 10 | ARB/USD | 38.581 | 0.1006 | +0.10% | 0.03x |
| 11 | ENA/USD | 37.882 | 0.101 | +0.30% | 0.50x |
| 12 | CC/USD | 35.777 | 0.07032 | -0.40% | 1.47x |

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

- Persisted scans: 4140; predictions: 39852; observations: 2504635.
- Matured sampled outcomes across 1/6/24/48h: 118316; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49352517751 · **Generation:** 4140 · **Legacy run:** 49352517751
**Main quote time:** 2026-12-14T17:52:08.628994+00:00 · **Legacy report time:** 2026-12-14T17:52:31.392062+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD ⭐ | 0.03933 | 88.98 | +0.41% | 2.12x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00746 | 86.88 | +0.95% | 1.30x | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD ⭐ | 150.8813 | 81.34 | +0.31% | 2.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | FIGHT/USD ⭐ | 0.04217 | 75.20 | +0.43% | 1.65x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 5 | STRK/USD | 0.04 | 60.35 | +0.79% | 0.90x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 62.27 | 56.51 | +0.24% | 0.34x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRUMP/USD | 0.7668 | 42.79 | -0.89% | 0.48x | WEAK 16/100 | EXTREME 93/100 | Do nothing |
| 8 | XDC/USD | 0.02451 | 39.48 | -0.41% | 1.26x | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing |
| 9 | CC/USD | 0.07032 | 38.45 | -0.40% | 1.47x | WEAK 39/100 | HIGH 66/100 | Watch |
| 10 | ENA/USD | 0.101 | 34.39 | +0.30% | 0.50x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.277808 | 33.61 | -0.05% | 0.28x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ARB/USD | 0.1006 | 29.38 | +0.10% | 0.03x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00746 | 80.56 | +0.95% | 1.30x | 6329 | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | SAPIEN/USD ⭐ | 0.03932 | 76.91 | +0.41% | 2.12x | 4547 | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 150.8813 | 72.41 | +0.31% | 2.93x | 9602 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | FIGHT/USD ⭐ | 0.04214 | 71.17 | +0.43% | 1.65x | 2065 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** SAPIEN/USD, MON/USD, TAO/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
