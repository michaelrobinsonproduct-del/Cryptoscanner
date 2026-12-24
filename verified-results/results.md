# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T04:00:21.815971+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51504430324
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6d49c1dcf79b050e20107eec9835d508e841b8de (atomic ledger/results publication)
**Ledger generation:** 5232 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00851 | 59.306 | 44.306 | +1.79% | +0.00% | 2.92x | 11.8 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0498813 | 55.765 | 56.756 | +0.29% | +0.25% | 0.78x | 0.5 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XRP/USD | 0.77847 | 53.316 | 56.613 | +0.54% | +0.22% | 0.56x | 4.4 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TAO/USD | 170.2966 | 48.422 | 57.062 | +0.91% | +0.06% | 0.10x | 8.6 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRX/USD | 0.285051 | 43.540 | 41.148 | +0.26% | +0.12% | 1.18x | 1.4 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.16444 | 41.072 | 46.464 | +1.76% | +0.18% | 0.37x | 9.7 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 4.384 | 35.534 | 36.648 | +0.59% | -0.04% | 0.91x | 5.9 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07967 | 34.708 | 40.920 | +0.85% | +0.24% | 0.26x | 1.3 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | XTEN/USD | 0.1744 | 31.127 | 39.736 | +3.75% | +0.23% | 0.02x | 34.5 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.1169 | 16.995 | 26.539 | +0.70% | -0.59% | 0.34x | 27.5 | 2026-12-24T04:00:14.539958+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 57.062 | 170.2966 | +0.06% | 0.10x |
| 2 | XDG/USD | 56.756 | 0.0498813 | +0.25% | 0.78x |
| 3 | XRP/USD | 56.613 | 0.77847 | +0.22% | 0.56x |
| 4 | ONDO/USD | 46.464 | 0.16444 | +0.18% | 0.37x |
| 5 | MON/USD | 44.306 | 0.00851 | +0.00% | 2.92x |
| 6 | TRX/USD | 41.148 | 0.285051 | +0.12% | 1.18x |
| 7 | CC/USD | 40.920 | 0.07967 | +0.24% | 0.26x |
| 8 | XTEN/USD | 39.736 | 0.1744 | +0.23% | 0.02x |
| 9 | UNI/USD | 36.648 | 4.384 | -0.04% | 0.91x |
| 10 | USELESS/USD | 26.539 | 0.1169 | -0.59% | 0.34x |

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

- Persisted scans: 5232; predictions: 50526; observations: 3159710.
- Matured sampled outcomes across 1/6/24/48h: 149168; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1081 (sampled only; not a success-rate estimate).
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

**Writer:** 51504430324 · **Generation:** 5232 · **Legacy run:** 51504430324
**Main quote time:** 2026-12-24T04:00:21.815971+00:00 · **Legacy report time:** 2026-12-24T04:01:11.106238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00851 | 59.31 | +0.00% | 2.92x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0498813 | 55.77 | +0.25% | 0.78x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD | 0.77847 | 53.32 | +0.22% | 0.56x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | TAO/USD | 170.2966 | 48.42 | +0.06% | 0.10x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRX/USD ⭐ | 0.285051 | 43.54 | +0.12% | 1.18x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | ONDO/USD | 0.16444 | 41.07 | +0.18% | 0.37x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 4.384 | 35.53 | -0.04% | 0.91x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | CC/USD | 0.07967 | 34.71 | +0.24% | 0.26x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 9 | XTEN/USD | 0.1744 | 31.13 | +0.23% | 0.02x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 10 | USELESS/USD | 0.1169 | 17.00 | -0.59% | 0.34x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.285076 | 45.42 | +0.12% | 1.18x | 4930 | MODERATE 58/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
