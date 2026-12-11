# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T19:56:01.809559+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48862277483
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 40ba51b7f0ab7ab5479bdba25240584f6e0765f1 (atomic ledger/results publication)
**Ledger generation:** 3826 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1013 | 92.761 | 84.421 | +4.91% | +0.12% | 1.77x | 9.9 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 39.33 | 91.891 | 97.457 | +9.16% | -0.40% | 0.65x | 5.1 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XLM/USD | 0.121381 | 86.530 | 73.986 | +3.49% | -0.49% | 2.74x | 2.3 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.3199 | 80.263 | 68.216 | +5.26% | -0.59% | 2.80x | 15.7 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025352 | 72.298 | 73.685 | +9.23% | +0.60% | 0.56x | 4.7 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5748 | 71.914 | 58.907 | +0.81% | -0.40% | 3.20x | 3.5 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.124714 | 61.637 | 46.973 | +0.35% | -0.07% | 7.53x | 5.3 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DOT/USD | 0.543 | 60.186 | 45.738 | +1.86% | -0.11% | 4.04x | 3.7 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 9 | AUD/USD | 0.65213 | 56.550 | 41.696 | +0.48% | -0.03% | 9.28x | 2.3 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XAUT/USD | 3697.6 | 56.428 | 41.225 | +1.11% | +0.04% | 5.93x | 0.3 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ENA/USD | 0.0953 | 51.261 | 52.974 | +2.58% | +0.32% | 0.67x | 10.5 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0470624 | 47.654 | 52.684 | +0.36% | -0.09% | 0.54x | 0.4 | 2026-12-11T19:55:53.639569+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.457 | 39.33 | -0.40% | 0.65x |
| 2 | ALGO/USD | 84.421 | 0.1013 | +0.12% | 1.77x |
| 3 | XLM/USD | 73.986 | 0.121381 | -0.49% | 2.74x |
| 4 | SENT/USD | 73.685 | 0.025352 | +0.60% | 0.56x |
| 5 | GRASS/USD | 68.216 | 0.3199 | -0.59% | 2.80x |
| 6 | SUI/USD | 58.907 | 0.5748 | -0.40% | 3.20x |
| 7 | ENA/USD | 52.974 | 0.0953 | +0.32% | 0.67x |
| 8 | XDG/USD | 52.684 | 0.0470624 | -0.09% | 0.54x |
| 9 | ADA/USD | 46.973 | 0.124714 | -0.07% | 7.53x |
| 10 | DOT/USD | 45.738 | 0.543 | -0.11% | 4.04x |
| 11 | AUD/USD | 41.696 | 0.65213 | -0.03% | 9.28x |
| 12 | XAUT/USD | 41.225 | 3697.6 | +0.04% | 5.93x |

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

- Persisted scans: 3826; predictions: 36163; observations: 2315728.
- Matured sampled outcomes across 1/6/24/48h: 103866; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 731 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48862277483 · **Generation:** 3826 · **Legacy run:** 48862277483
**Main quote time:** 2026-12-11T19:56:01.809559+00:00 · **Legacy report time:** 2026-12-11T19:56:41.276327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1013 | 92.76 | +0.12% | 1.77x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD | 39.33 | 91.89 | -0.40% | 0.65x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | XLM/USD | 0.121381 | 86.53 | -0.49% | 2.74x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | GRASS/USD | 0.3199 | 80.26 | -0.59% | 2.80x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 5 | SENT/USD | 0.025352 | 72.30 | +0.60% | 0.56x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 6 | SUI/USD | 0.5748 | 71.91 | -0.40% | 3.20x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.124714 | 61.64 | -0.07% | 7.53x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | DOT/USD | 0.543 | 60.19 | -0.11% | 4.04x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 9 | AUD/USD | 0.65213 | 56.55 | -0.03% | 9.28x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | XAUT/USD | 3697.6 | 56.43 | +0.04% | 5.93x | STRONG 73/100 | HIGH 60/100 | Watch |
| 11 | ENA/USD | 0.0953 | 51.26 | +0.32% | 0.67x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 12 | XDG/USD | 0.0470624 | 47.65 | -0.09% | 0.54x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10135 | 89.65 | +0.12% | 1.77x | 17600 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
