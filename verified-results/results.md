# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T17:43:22.818168+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52577054641
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 86a90e4996dba6aefe49734fe60796766860a7fb (atomic ledger/results publication)
**Ledger generation:** 5832 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11531 | 108.160 | 91.857 | +8.16% | +1.30% | 1.98x | 14.7 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | GENIUS/USD | 0.2044 | 82.700 | 68.424 | +7.98% | +3.15% | 0.85x | 14.7 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 66/100 | EXTREME 90/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 862.31 | 80.322 | 89.502 | +5.54% | -0.68% | 0.42x | 8.6 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2779 | 72.759 | 73.360 | +3.25% | -0.30% | 1.09x | 8.8 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ZRX/USD | 0.06532 | 72.115 | 60.762 | +7.70% | -0.09% | 2.18x | 33.7 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.3863 | 71.054 | 49.899 | +2.08% | +1.23% | 8.21x | 2.9 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | CC/USD | 0.09179 | 70.856 | 68.386 | +3.72% | -2.19% | 2.34x | 6.5 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | LTC/USD | 40.09 | 67.611 | 57.181 | +0.68% | -0.91% | 2.85x | 5.0 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003326 | 63.499 | 67.936 | +4.89% | +0.15% | 0.48x | 12.1 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | CAP/USD | 0.104112 | 62.989 | 62.303 | +4.33% | -0.26% | 1.20x | 2.4 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | XMR/USD | 397.84 | 47.926 | 50.699 | +1.18% | -0.14% | 0.79x | 7.8 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ZAMA/USD | 0.03012 | 46.560 | 54.870 | +4.08% | -0.03% | 0.19x | 10.0 | 2026-12-29T17:43:16.196251+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.857 | 0.11531 | +1.30% | 1.98x |
| 2 | ZEC/USD | 89.502 | 862.31 | -0.68% | 0.42x |
| 3 | NEAR/USD | 73.360 | 2.2779 | -0.30% | 1.09x |
| 4 | GENIUS/USD | 68.424 | 0.2044 | +3.15% | 0.85x |
| 5 | CC/USD | 68.386 | 0.09179 | -2.19% | 2.34x |
| 6 | PENGU/USD | 67.936 | 0.003326 | +0.15% | 0.48x |
| 7 | CAP/USD | 62.303 | 0.104112 | -0.26% | 1.20x |
| 8 | ZRX/USD | 60.762 | 0.06532 | -0.09% | 2.18x |
| 9 | LTC/USD | 57.181 | 40.09 | -0.91% | 2.85x |
| 10 | ZAMA/USD | 54.870 | 0.03012 | -0.03% | 0.19x |
| 11 | XMR/USD | 50.699 | 397.84 | -0.14% | 0.79x |
| 12 | PEARL/USD | 49.899 | 1.3863 | +1.23% | 8.21x |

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

- Persisted scans: 5832; predictions: 56055; observations: 3521970.
- Matured sampled outcomes across 1/6/24/48h: 170667; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52577054641 · **Generation:** 5832 · **Legacy run:** 52577054641
**Main quote time:** 2026-12-29T17:43:22.818168+00:00 · **Legacy report time:** 2026-12-29T17:44:01.765962+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11531 | 108.16 | +1.30% | 1.98x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | GENIUS/USD | 0.2044 | 82.70 | +3.15% | 0.85x | MODERATE 66/100 | EXTREME 90/100 | Do nothing |
| 3 | ZEC/USD | 862.31 | 80.32 | -0.68% | 0.42x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | NEAR/USD | 2.2779 | 72.76 | -0.30% | 1.09x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | ZRX/USD | 0.06532 | 72.12 | -0.09% | 2.18x | MODERATE 56/100 | VERY_HIGH 78/100 | Watch |
| 6 | PEARL/USD | 1.3863 | 71.05 | +1.23% | 8.21x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | CC/USD | 0.09179 | 70.86 | -2.19% | 2.34x | MODERATE 65/100 | HIGH 65/100 | Do nothing |
| 8 | LTC/USD | 40.09 | 67.61 | -0.91% | 2.85x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | PENGU/USD | 0.003326 | 63.50 | +0.15% | 0.48x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 10 | CAP/USD | 0.104112 | 62.99 | -0.26% | 1.20x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 11 | XMR/USD | 397.84 | 47.93 | -0.14% | 0.79x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 12 | ZAMA/USD | 0.03012 | 46.56 | -0.03% | 0.19x | WEAK 28/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11514 | 92.82 | +1.30% | 1.98x | 9987 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD | 0.06107 | 91.11 | +1.45% | 3.31x | 8963 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | PROS/USD | 0.582 | 69.86 | +0.64% | 2.44x | 2713 | STRONG 85/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
