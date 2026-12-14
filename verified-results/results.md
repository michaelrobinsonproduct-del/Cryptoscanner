# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T16:11:57.847225+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49331048770
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 533b9700e6e20abc5781fb54b38f60416ca7246c (atomic ledger/results publication)
**Ledger generation:** 4130 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 155.9581 | 82.338 | 86.298 | +5.18% | -0.52% | 0.86x | 10.0 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.68 | 72.042 | 67.416 | +2.00% | +0.90% | 1.01x | 3.2 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9976 | 63.781 | 45.786 | +1.06% | +0.60% | 5.29x | 4.5 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BASED/USD | 0.04367 | 62.952 | 65.449 | +7.46% | +0.58% | 0.46x | 20.5 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7791 | 59.978 | 70.927 | +6.33% | -1.30% | 0.56x | 15.4 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1021 | 55.542 | 54.312 | +3.44% | +0.20% | 1.02x | 9.8 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09365 | 52.294 | 41.277 | +0.75% | +1.40% | 1.40x | 8.6 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 57.61 | 49.497 | 56.326 | +0.31% | -0.03% | 0.33x | 1.7 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | MORPHO/USD | 1.35451 | 44.586 | 51.624 | +3.35% | -0.09% | 0.34x | 5.9 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.279068 | 38.138 | 43.387 | +1.04% | +0.18% | 0.39x | 0.9 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1021 | 37.681 | 45.425 | +1.39% | +0.39% | 0.03x | 9.8 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ATOM/USD | 0.99 | 33.391 | 35.280 | +1.41% | -0.03% | 0.83x | 11.1 | 2026-12-14T16:11:49.701900+00:00 | Not calibrated | WEAK 17/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 86.298 | 155.9581 | -0.52% | 0.86x |
| 2 | TRUMP/USD | 70.927 | 0.7791 | -1.30% | 0.56x |
| 3 | HYPE/USD | 67.416 | 62.68 | +0.90% | 1.01x |
| 4 | BASED/USD | 65.449 | 0.04367 | +0.58% | 0.46x |
| 5 | SOL/USD | 56.326 | 57.61 | -0.03% | 0.33x |
| 6 | ARB/USD | 54.312 | 0.1021 | +0.20% | 1.02x |
| 7 | MORPHO/USD | 51.624 | 1.35451 | -0.09% | 0.34x |
| 8 | UNI/USD | 45.786 | 3.9976 | +0.60% | 5.29x |
| 9 | ENA/USD | 45.425 | 0.1021 | +0.39% | 0.03x |
| 10 | TRX/USD | 43.387 | 0.279068 | +0.18% | 0.39x |
| 11 | ALGO/USD | 41.277 | 0.09365 | +1.40% | 1.40x |
| 12 | ATOM/USD | 35.280 | 0.99 | -0.03% | 0.83x |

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

- Persisted scans: 4130; predictions: 39732; observations: 2498615.
- Matured sampled outcomes across 1/6/24/48h: 117929; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49331048770 · **Generation:** 4130 · **Legacy run:** 49331048770
**Main quote time:** 2026-12-14T16:11:57.847225+00:00 · **Legacy report time:** 2026-12-14T16:12:39.106693+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 155.9581 | 82.34 | -0.52% | 0.86x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.68 | 72.04 | +0.90% | 1.01x | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | UNI/USD | 3.9976 | 63.78 | +0.60% | 5.29x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | BASED/USD | 0.04367 | 62.95 | +0.58% | 0.46x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 5 | TRUMP/USD | 0.7791 | 59.98 | -1.30% | 0.56x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 6 | ARB/USD ⭐ | 0.1021 | 55.54 | +0.20% | 1.02x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 7 | ALGO/USD | 0.09365 | 52.29 | +1.40% | 1.40x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 57.61 | 49.50 | -0.03% | 0.33x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | MORPHO/USD | 1.35451 | 44.59 | -0.09% | 0.34x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 10 | TRX/USD | 0.279068 | 38.14 | +0.18% | 0.39x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 11 | ENA/USD | 0.1021 | 37.68 | +0.39% | 0.03x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | ATOM/USD | 0.99 | 33.39 | -0.03% | 0.83x | WEAK 17/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.66 | 71.99 | +0.90% | 1.01x | 12272 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | ARB/USD ⭐ | 0.1023 | 59.66 | +0.20% | 1.02x | 1457 | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** HYPE/USD, ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
