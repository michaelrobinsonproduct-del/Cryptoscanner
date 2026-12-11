# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T02:15:10.743666+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48695914712
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 759cefab40d57bad14a640ac08d281a1101f0f65 (atomic ledger/results publication)
**Ledger generation:** 3746 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04464 | 85.093 | 73.966 | +5.93% | +2.17% | 1.03x | 18.0 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 2 | LTC/USD | 36.2 | 67.948 | 56.921 | +0.47% | -0.79% | 12.64x | 2.8 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09879 | 65.029 | 67.118 | +2.31% | +0.06% | 0.76x | 8.1 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5751 | 60.731 | 53.297 | +0.86% | -0.36% | 1.93x | 3.5 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 47005 | 58.789 | 56.901 | +0.27% | -0.46% | 1.42x | 0.0 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 6 | APE/USD | 0.05288 | 58.124 | 51.283 | +3.75% | +1.54% | 0.91x | 15.1 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XMR/USD | 349.13 | 55.324 | 54.242 | +1.65% | -0.26% | 1.24x | 14.6 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0472794 | 53.961 | 48.507 | +0.82% | -0.34% | 1.72x | 0.2 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5368 | 48.569 | 41.265 | +0.69% | -0.76% | 2.11x | 1.9 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.613 | 39.733 | 40.633 | +0.54% | -0.43% | 1.12x | 5.3 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | SAPIEN/USD | 0.03351 | 33.500 | 42.185 | +1.85% | -1.09% | 0.68x | 3.0 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.124604 | 31.938 | 38.591 | +0.26% | -0.39% | 0.53x | 7.5 | 2026-12-11T02:15:04.728700+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.966 | 0.04464 | +2.17% | 1.03x |
| 2 | ALGO/USD | 67.118 | 0.09879 | +0.06% | 0.76x |
| 3 | LTC/USD | 56.921 | 36.2 | -0.79% | 12.64x |
| 4 | XBT/USD | 56.901 | 47005 | -0.46% | 1.42x |
| 5 | XMR/USD | 54.242 | 349.13 | -0.26% | 1.24x |
| 6 | SUI/USD | 53.297 | 0.5751 | -0.36% | 1.93x |
| 7 | APE/USD | 51.283 | 0.05288 | +1.54% | 0.91x |
| 8 | XDG/USD | 48.507 | 0.0472794 | -0.34% | 1.72x |
| 9 | SAPIEN/USD | 42.185 | 0.03351 | -1.09% | 0.68x |
| 10 | DOT/USD | 41.265 | 0.5368 | -0.76% | 2.11x |
| 11 | AVAX/USD | 40.633 | 5.613 | -0.43% | 1.12x |
| 12 | ADA/USD | 38.591 | 0.124604 | -0.39% | 0.53x |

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

- Persisted scans: 3746; predictions: 35214; observations: 2267979.
- Matured sampled outcomes across 1/6/24/48h: 100135; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 659 (sampled only; not a success-rate estimate).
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

**Writer:** 48695914712 · **Generation:** 3746 · **Legacy run:** 48695914712
**Main quote time:** 2026-12-11T02:15:10.743666+00:00 · **Legacy report time:** 2026-12-11T02:16:00.052531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04464 | 85.09 | +2.17% | 1.03x | STRONG 83/100 | HIGH 68/100 | Watch |
| 2 | LTC/USD | 36.2 | 67.95 | -0.79% | 12.64x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.09879 | 65.03 | +0.06% | 0.76x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 4 | SUI/USD | 0.5751 | 60.73 | -0.36% | 1.93x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 47005 | 58.79 | -0.46% | 1.42x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 6 | APE/USD | 0.05288 | 58.12 | +1.54% | 0.91x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 7 | XMR/USD | 349.13 | 55.32 | -0.26% | 1.24x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | XDG/USD | 0.0472794 | 53.96 | -0.34% | 1.72x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | DOT/USD | 0.5368 | 48.57 | -0.76% | 2.11x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 5.613 | 39.73 | -0.43% | 1.12x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | SAPIEN/USD | 0.03351 | 33.50 | -1.09% | 0.68x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 12 | ADA/USD | 0.124604 | 31.94 | -0.39% | 0.53x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04444 | 83.44 | +2.17% | 1.03x | 7142 | STRONG 82/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
