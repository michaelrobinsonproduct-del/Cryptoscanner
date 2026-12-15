# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T08:14:48.593431+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49494608933
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5900947fa0e36407acea3236aade36ccdb4bbf2d (atomic ledger/results publication)
**Ledger generation:** 4226 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.04089 | 86.723 | 71.967 | +6.43% | +2.58% | 1.19x | 9.8 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SYN/USD | 0.0755 | 80.211 | 48.795 | +5.30% | +3.28% | 3.81x | 39.9 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | STRONG 80/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09287 | 63.964 | 56.696 | +2.05% | +0.20% | 1.62x | 7.6 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00768 | 58.889 | 67.251 | +5.64% | -1.16% | 0.74x | 26.0 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07079 | 52.953 | 40.005 | +1.20% | -0.41% | 2.92x | 11.3 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03486 | 47.986 | 53.612 | +1.31% | +0.06% | 0.41x | 8.6 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | INJ/USD | 4.711 | 47.701 | 50.097 | +1.90% | -0.19% | 0.86x | 8.5 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | XAUT/USD | 3682.8 | 42.678 | 39.776 | +0.98% | -0.09% | 1.33x | 0.3 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 9 | STRK/USD | 0.04327 | 42.348 | 38.528 | +2.22% | +0.54% | 1.11x | 39.6 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | QNT/USD | 112.28 | 37.421 | 44.274 | +0.98% | -0.72% | 0.68x | 11.6 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | ICNT/USD | 0.4498 | 37.032 | 43.243 | +3.12% | +0.25% | 0.26x | 31.5 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | PAXG/USD | 3681.14 | 36.361 | 42.474 | +1.06% | -0.05% | 0.41x | 3.5 | 2026-12-15T08:14:42.460240+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SAPIEN/USD | 71.967 | 0.04089 | +2.58% | 1.19x |
| 2 | MON/USD | 67.251 | 0.00768 | -1.16% | 0.74x |
| 3 | ALGO/USD | 56.696 | 0.09287 | +0.20% | 1.62x |
| 4 | NIGHT/USD | 53.612 | 0.03486 | +0.06% | 0.41x |
| 5 | INJ/USD | 50.097 | 4.711 | -0.19% | 0.86x |
| 6 | SYN/USD | 48.795 | 0.0755 | +3.28% | 3.81x |
| 7 | QNT/USD | 44.274 | 112.28 | -0.72% | 0.68x |
| 8 | ICNT/USD | 43.243 | 0.4498 | +0.25% | 0.26x |
| 9 | PAXG/USD | 42.474 | 3681.14 | -0.05% | 0.41x |
| 10 | CC/USD | 40.005 | 0.07079 | -0.41% | 2.92x |
| 11 | XAUT/USD | 39.776 | 3682.8 | -0.09% | 1.33x |
| 12 | STRK/USD | 38.528 | 0.04327 | +0.54% | 1.11x |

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

- Persisted scans: 4226; predictions: 40628; observations: 2556398.
- Matured sampled outcomes across 1/6/24/48h: 121355; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 981 (sampled only; not a success-rate estimate).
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

**Writer:** 49494608933 · **Generation:** 4226 · **Legacy run:** 49494608933
**Main quote time:** 2026-12-15T08:14:48.593431+00:00 · **Legacy report time:** 2026-12-15T08:15:12.589540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD ⭐ | 0.04089 | 86.72 | +2.58% | 1.19x | STRONG 88/100 | HIGH 67/100 | Watch |
| 2 | SYN/USD ⭐ | 0.0755 | 80.21 | +3.28% | 3.81x | STRONG 90/100 | EXTREME 89/100 | Do nothing |
| 3 | ALGO/USD | 0.09287 | 63.96 | +0.20% | 1.62x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00768 | 58.89 | -1.16% | 0.74x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 5 | CC/USD | 0.07079 | 52.95 | -0.41% | 2.92x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.03486 | 47.99 | +0.06% | 0.41x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | INJ/USD | 4.711 | 47.70 | -0.19% | 0.86x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 8 | XAUT/USD | 3682.8 | 42.68 | -0.09% | 1.33x | WEAK 41/100 | HIGH 66/100 | Watch |
| 9 | STRK/USD ⭐ | 0.04327 | 42.35 | +0.54% | 1.11x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 10 | QNT/USD | 112.28 | 37.42 | -0.72% | 0.68x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | ICNT/USD | 0.4498 | 37.03 | +0.25% | 0.26x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 12 | PAXG/USD | 3681.14 | 36.36 | -0.05% | 0.41x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYN/USD ⭐ | 0.0754 | 77.28 | +2.31% | 4.12x | 1605 | STRONG 89/100 | VERY_HIGH 79/100 | Watch |
| 2 | SAPIEN/USD ⭐ | 0.04085 | 75.43 | +1.21% | 1.17x | 5256 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03487 | 72.53 | +1.99% | 3.22x | 19521 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.04318 | 55.57 | +0.42% | 1.14x | 7028 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** SAPIEN/USD, SYN/USD, NIGHT/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
