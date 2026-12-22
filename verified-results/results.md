# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T19:39:02.998793+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51150546286
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2444f2fc28f399afc3056e8675f73edf2da5430e (atomic ledger/results publication)
**Ledger generation:** 5059 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10484 | 110.781 | 99.523 | +8.77% | -0.64% | 2.45x | 1.0 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00793 | 66.682 | 66.395 | +6.73% | +1.03% | 0.52x | 25.3 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | TRX/USD | 0.278821 | 64.932 | 50.244 | +0.50% | -0.06% | 2.88x | 1.1 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 45265.9 | 61.397 | 59.160 | +0.60% | +0.24% | 1.10x | 0.0 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15209 | 60.348 | 70.593 | +2.99% | -0.58% | 0.27x | 10.5 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.096714 | 54.112 | 42.244 | +1.26% | +0.27% | 2.05x | 0.1 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 7 | CC/USD | 0.08208 | 49.171 | 55.969 | +2.27% | -0.23% | 0.44x | 4.9 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0478703 | 43.041 | 45.970 | +0.37% | +0.57% | 0.42x | 0.5 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 443.08 | 37.367 | 39.834 | +0.47% | +0.22% | 0.64x | 2.0 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DCR/USD | 7.405 | 32.191 | 39.689 | +1.44% | -0.09% | 0.30x | 2.7 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4233 | 28.243 | 36.155 | +0.30% | -0.80% | 0.61x | 5.6 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | W/USD | 0.00616 | 17.764 | 28.943 | +0.62% | -0.82% | 0.29x | 13.0 | 2026-12-22T19:38:55.755720+00:00 | Not calibrated | WEAK 9/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 99.523 | 0.10484 | -0.64% | 2.45x |
| 2 | ONDO/USD | 70.593 | 0.15209 | -0.58% | 0.27x |
| 3 | MON/USD | 66.395 | 0.00793 | +1.03% | 0.52x |
| 4 | XBT/USD | 59.160 | 45265.9 | +0.24% | 1.10x |
| 5 | CC/USD | 55.969 | 0.08208 | -0.23% | 0.44x |
| 6 | TRX/USD | 50.244 | 0.278821 | -0.06% | 2.88x |
| 7 | XDG/USD | 45.970 | 0.0478703 | +0.57% | 0.42x |
| 8 | CAP/USD | 42.244 | 0.096714 | +0.27% | 2.05x |
| 9 | BNB/USD | 39.834 | 443.08 | +0.22% | 0.64x |
| 10 | DCR/USD | 39.689 | 7.405 | -0.09% | 0.30x |
| 11 | PEARL/USD | 36.155 | 1.4233 | -0.80% | 0.61x |
| 12 | W/USD | 28.943 | 0.00616 | -0.82% | 0.29x |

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

- Persisted scans: 5059; predictions: 49333; observations: 3055854.
- Matured sampled outcomes across 1/6/24/48h: 144194; gap abstentions: 49190. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1009 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51150546286 · **Generation:** 5059 · **Legacy run:** 51150546286
**Main quote time:** 2026-12-22T19:39:02.998793+00:00 · **Legacy report time:** 2026-12-22T19:39:56.989278+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10484 | 110.78 | -0.64% | 2.45x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00793 | 66.68 | +1.03% | 0.52x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 3 | TRX/USD | 0.278821 | 64.93 | -0.06% | 2.88x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD ⭐ | 45265.9 | 61.40 | +0.24% | 1.10x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | ONDO/USD | 0.15209 | 60.35 | -0.58% | 0.27x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | CAP/USD ⭐ | 0.096714 | 54.11 | +0.27% | 2.05x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 7 | CC/USD | 0.08208 | 49.17 | -0.23% | 0.44x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.0478703 | 43.04 | +0.57% | 0.42x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 443.08 | 37.37 | +0.22% | 0.64x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | DCR/USD | 7.405 | 32.19 | -0.09% | 0.30x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 11 | PEARL/USD | 1.4233 | 28.24 | -0.80% | 0.61x | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | W/USD | 0.00616 | 17.76 | -0.82% | 0.29x | WEAK 9/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45308.1 | 61.37 | +0.24% | 1.10x | 152669 | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | CAP/USD ⭐ | 0.096599 | 57.60 | +0.27% | 2.05x | 5298 | STRONG 94/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XBT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
