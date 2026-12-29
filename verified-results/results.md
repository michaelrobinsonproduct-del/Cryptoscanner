# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T16:03:44.043017+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52558420112
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 068e1cbe615e5bfbab69df0d0171fbff3afa70d9 (atomic ledger/results publication)
**Ledger generation:** 5822 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05874 | 95.793 | 80.297 | +7.78% | +1.78% | 1.66x | 15.3 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 847 | 92.179 | 80.264 | +3.67% | +1.28% | 1.55x | 0.8 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PENGU/USD | 0.003454 | 86.760 | 80.635 | +8.92% | +1.97% | 0.63x | 5.8 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.09539 | 86.757 | 88.160 | +7.79% | +0.29% | 0.71x | 8.4 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10803 | 70.979 | 51.784 | +1.33% | +0.84% | 4.31x | 9.3 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LTC/USD | 39.99 | 66.467 | 56.738 | +0.43% | +0.55% | 1.70x | 2.5 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2389 | 62.647 | 62.919 | +1.48% | +0.72% | 0.61x | 4.9 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | FIL/USD | 0.4374 | 50.656 | 57.980 | +4.44% | -0.46% | 0.50x | 9.2 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | VVV/USD | 36.874 | 49.421 | 55.706 | +0.43% | +0.23% | 0.26x | 4.6 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CAP/USD | 0.104306 | 46.072 | 56.557 | +4.53% | -0.87% | 0.38x | 16.5 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | WEAK 23/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XMR/USD | 397.44 | 45.451 | 50.030 | +1.08% | +0.23% | 0.43x | 8.6 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286204 | 34.316 | 41.102 | +0.67% | +0.06% | 0.29x | 1.5 | 2026-12-29T16:03:37.661127+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.160 | 0.09539 | +0.29% | 0.71x |
| 2 | PENGU/USD | 80.635 | 0.003454 | +1.97% | 0.63x |
| 3 | STRK/USD | 80.297 | 0.05874 | +1.78% | 1.66x |
| 4 | ZEC/USD | 80.264 | 847 | +1.28% | 1.55x |
| 5 | NEAR/USD | 62.919 | 2.2389 | +0.72% | 0.61x |
| 6 | FIL/USD | 57.980 | 0.4374 | -0.46% | 0.50x |
| 7 | LTC/USD | 56.738 | 39.99 | +0.55% | 1.70x |
| 8 | CAP/USD | 56.557 | 0.104306 | -0.87% | 0.38x |
| 9 | VVV/USD | 55.706 | 36.874 | +0.23% | 0.26x |
| 10 | ALGO/USD | 51.784 | 0.10803 | +0.84% | 4.31x |
| 11 | XMR/USD | 50.030 | 397.44 | +0.23% | 0.43x |
| 12 | TRX/USD | 41.102 | 0.286204 | +0.06% | 0.29x |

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

- Persisted scans: 5822; predictions: 55935; observations: 3515921.
- Matured sampled outcomes across 1/6/24/48h: 170270; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52558420112 · **Generation:** 5822 · **Legacy run:** 52558420112
**Main quote time:** 2026-12-29T16:03:44.043017+00:00 · **Legacy report time:** 2026-12-29T16:04:26.670540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05874 | 95.79 | +1.78% | 1.66x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 847 | 92.18 | +1.28% | 1.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD | 0.003454 | 86.76 | +1.97% | 0.63x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.09539 | 86.76 | +0.29% | 0.71x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.10803 | 70.98 | +0.84% | 4.31x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD | 39.99 | 66.47 | +0.55% | 1.70x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2389 | 62.65 | +0.72% | 0.61x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | FIL/USD | 0.4374 | 50.66 | -0.46% | 0.50x | WEAK 30/100 | EXTREME 88/100 | Do nothing |
| 9 | VVV/USD | 36.874 | 49.42 | +0.23% | 0.26x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | CAP/USD | 0.104306 | 46.07 | -0.87% | 0.38x | WEAK 23/100 | EXTREME 87/100 | Do nothing |
| 11 | XMR/USD | 397.44 | 45.45 | +0.23% | 0.43x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.286204 | 34.32 | +0.06% | 0.29x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 848.02 | 96.49 | +1.28% | 1.55x | 29990 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05871 | 85.75 | +1.78% | 1.66x | 8503 | STRONG 93/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** STRK/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
