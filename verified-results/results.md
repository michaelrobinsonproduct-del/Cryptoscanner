# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T05:04:51.291161+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48476097784
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e738d543f75e34629934139caa6b2cbcf882614f (atomic ledger/results publication)
**Ledger generation:** 3634 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08327 | 75.165 | 72.803 | +8.28% | +0.90% | 0.79x | 31.3 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | TAO/USD | 152.7146 | 68.930 | 62.762 | +1.73% | -0.09% | 1.66x | 8.6 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 359.69 | 51.930 | 53.535 | +0.69% | +0.07% | 0.80x | 12.5 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | VVV/USD | 25.351 | 51.804 | 59.972 | +2.00% | -0.66% | 0.51x | 9.9 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | DOT/USD | 0.546 | 45.303 | 53.773 | +1.39% | -0.46% | 0.38x | 1.8 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | GRASS/USD | 0.2853 | 43.185 | 33.896 | +0.74% | -1.14% | 22.39x | 10.5 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.04163 | 41.863 | 44.049 | +2.41% | +0.82% | 0.37x | 7.2 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7718 | 39.929 | 33.855 | +0.69% | +0.04% | 1.59x | 10.4 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 9 | FET/USD | 0.088 | 37.433 | 43.684 | +1.27% | +0.45% | 0.15x | 22.7 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ATOM/USD | 1.0197 | 34.521 | 28.354 | +0.57% | -0.29% | 1.76x | 14.7 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07062 | 34.330 | 35.248 | +0.64% | -0.11% | 0.96x | 8.5 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | XPL/USD | 0.0249 | 34.319 | 38.968 | +1.34% | -0.20% | 0.64x | 12.0 | 2026-12-10T05:04:43.443975+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 72.803 | 0.08327 | +0.90% | 0.79x |
| 2 | TAO/USD | 62.762 | 152.7146 | -0.09% | 1.66x |
| 3 | VVV/USD | 59.972 | 25.351 | -0.66% | 0.51x |
| 4 | DOT/USD | 53.773 | 0.546 | -0.46% | 0.38x |
| 5 | XMR/USD | 53.535 | 359.69 | +0.07% | 0.80x |
| 6 | ZAMA/USD | 44.049 | 0.04163 | +0.82% | 0.37x |
| 7 | FET/USD | 43.684 | 0.088 | +0.45% | 0.15x |
| 8 | XPL/USD | 38.968 | 0.0249 | -0.20% | 0.64x |
| 9 | CC/USD | 35.248 | 0.07062 | -0.11% | 0.96x |
| 10 | GRASS/USD | 33.896 | 0.2853 | -1.14% | 22.39x |
| 11 | TRUMP/USD | 33.855 | 0.7718 | +0.04% | 1.59x |
| 12 | ATOM/USD | 28.354 | 1.0197 | -0.29% | 1.76x |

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

- Persisted scans: 3634; predictions: 34174; observations: 2201698.
- Matured sampled outcomes across 1/6/24/48h: 96214; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 646 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48476097784 · **Generation:** 3634 · **Legacy run:** 48476097784
**Main quote time:** 2026-12-10T05:04:51.291161+00:00 · **Legacy report time:** 2026-12-10T05:05:34.021129+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08327 | 75.17 | +0.90% | 0.79x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 2 | TAO/USD ⭐ | 152.7146 | 68.93 | -0.09% | 1.66x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 359.69 | 51.93 | +0.07% | 0.80x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | VVV/USD | 25.351 | 51.80 | -0.66% | 0.51x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | DOT/USD | 0.546 | 45.30 | -0.46% | 0.38x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | GRASS/USD | 0.2853 | 43.18 | -1.14% | 22.39x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZAMA/USD | 0.04163 | 41.86 | +0.82% | 0.37x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 8 | TRUMP/USD | 0.7718 | 39.93 | +0.04% | 1.59x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 9 | FET/USD | 0.088 | 37.43 | +0.45% | 0.15x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 10 | ATOM/USD | 1.0197 | 34.52 | -0.29% | 1.76x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | CC/USD ⭐ | 0.07062 | 34.33 | -0.11% | 0.96x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | XPL/USD ⭐ | 0.0249 | 34.32 | -0.20% | 0.64x | WEAK 27/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08335 | 91.12 | +2.23% | 2.59x | 12058 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 152.5106 | 64.73 | +0.31% | 2.53x | 9975 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | XPL/USD ⭐ | 0.02492 | 47.08 | +0.52% | 1.76x | 7381 | STRONG 79/100 | HIGH 60/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.07074 | 41.99 | +0.20% | 1.74x | 4404 | MODERATE 66/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TRUST/USD, TAO/USD, CC/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
