# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T05:16:02.774724+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48477370399
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9dc03e44bf8bb498f10d55cd97229119bc92ff8d (atomic ledger/results publication)
**Ledger generation:** 3635 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08137 | 85.278 | 75.386 | +5.81% | -1.02% | 11.33x | 17.2 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | TAO/USD | 152.4718 | 79.076 | 62.722 | +1.56% | +0.27% | 3.28x | 6.4 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 25.326 | 53.757 | 58.672 | +1.90% | -0.55% | 0.78x | 10.7 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.07065 | 53.231 | 36.953 | +0.68% | +0.26% | 5.39x | 5.7 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XMR/USD | 359.06 | 48.602 | 52.026 | +0.51% | -0.12% | 0.72x | 13.1 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | DOT/USD | 0.5454 | 48.483 | 51.136 | +1.28% | +0.35% | 0.56x | 5.5 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.04175 | 41.237 | 46.121 | +2.71% | +0.34% | 0.34x | 7.2 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | FET/USD | 0.0881 | 35.882 | 44.425 | +1.38% | -0.68% | 0.48x | 22.7 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | WEAK 13/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | GRASS/USD | 0.2858 | 32.341 | 36.895 | +0.92% | -0.10% | 0.60x | 7.0 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | FUN/USD | 0.0108 | 26.731 | 28.678 | +0.28% | -0.37% | 0.99x | 9.3 | 2026-12-10T05:15:54.149249+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 75.386 | 0.08137 | -1.02% | 11.33x |
| 2 | TAO/USD | 62.722 | 152.4718 | +0.27% | 3.28x |
| 3 | VVV/USD | 58.672 | 25.326 | -0.55% | 0.78x |
| 4 | XMR/USD | 52.026 | 359.06 | -0.12% | 0.72x |
| 5 | DOT/USD | 51.136 | 0.5454 | +0.35% | 0.56x |
| 6 | ZAMA/USD | 46.121 | 0.04175 | +0.34% | 0.34x |
| 7 | FET/USD | 44.425 | 0.0881 | -0.68% | 0.48x |
| 8 | CC/USD | 36.953 | 0.07065 | +0.26% | 5.39x |
| 9 | GRASS/USD | 36.895 | 0.2858 | -0.10% | 0.60x |
| 10 | FUN/USD | 28.678 | 0.0108 | -0.37% | 0.99x |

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

- Persisted scans: 3635; predictions: 34184; observations: 2202296.
- Matured sampled outcomes across 1/6/24/48h: 96256; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 647 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48477370399 · **Generation:** 3635 · **Legacy run:** 48477370399
**Main quote time:** 2026-12-10T05:16:02.774724+00:00 · **Legacy report time:** 2026-12-10T05:16:43.539587+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.08137 | 85.28 | -1.02% | 11.33x | MODERATE 68/100 | VERY_HIGH 71/100 | Watch |
| 2 | TAO/USD ⭐ | 152.4718 | 79.08 | +0.27% | 3.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 25.326 | 53.76 | -0.55% | 0.78x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | CC/USD | 0.07065 | 53.23 | +0.26% | 5.39x | STRONG 82/100 | HIGH 60/100 | Watch |
| 5 | XMR/USD | 359.06 | 48.60 | -0.12% | 0.72x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | DOT/USD | 0.5454 | 48.48 | +0.35% | 0.56x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZAMA/USD | 0.04175 | 41.24 | +0.34% | 0.34x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 8 | FET/USD | 0.0881 | 35.88 | -0.68% | 0.48x | WEAK 13/100 | EXTREME 88/100 | Do nothing |
| 9 | GRASS/USD | 0.2858 | 32.34 | -0.10% | 0.60x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | FUN/USD | 0.0108 | 26.73 | -0.37% | 0.99x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.6573 | 66.06 | +0.27% | 3.28x | 9983 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 35.99 | 53.47 | +0.53% | 7.71x | 13963 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
