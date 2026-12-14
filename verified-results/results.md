# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T11:51:51.821443+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49279424509
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 03d26594800136c039cb5c3183d933c7ba7520a0 (atomic ledger/results publication)
**Ledger generation:** 4104 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00721 | 73.430 | 76.699 | +6.66% | -0.96% | 1.15x | 13.9 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 4.9697 | 60.933 | 41.705 | +1.79% | +0.85% | 3.10x | 7.3 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 3 | STRK/USD | 0.03928 | 58.859 | 52.299 | +2.27% | -1.20% | 2.26x | 2.5 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | MODERATE 59/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | WLFI/USD | 0.00686 | 55.322 | 61.575 | +7.86% | +0.15% | 0.30x | 29.2 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | WEAK 38/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 61.78 | 55.265 | 57.140 | +0.54% | +0.19% | 0.72x | 3.2 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09458 | 54.901 | 48.337 | +1.75% | +0.19% | 1.56x | 9.5 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 150.6998 | 50.090 | 53.391 | +1.64% | -0.35% | 0.85x | 10.0 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.278148 | 42.993 | 40.159 | +0.71% | +0.07% | 1.25x | 0.0 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 9 | CC/USD | 0.0719 | 38.021 | 47.362 | +2.52% | -0.06% | 0.09x | 7.0 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.9999 | 37.352 | 44.011 | +1.11% | -0.36% | 0.51x | 5.2 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.04751 | 31.684 | 34.847 | +0.64% | -0.08% | 0.73x | 4.2 | 2026-12-14T11:51:44.753037+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.699 | 0.00721 | -0.96% | 1.15x |
| 2 | WLFI/USD | 61.575 | 0.00686 | +0.15% | 0.30x |
| 3 | HYPE/USD | 57.140 | 61.78 | +0.19% | 0.72x |
| 4 | TAO/USD | 53.391 | 150.6998 | -0.35% | 0.85x |
| 5 | STRK/USD | 52.299 | 0.03928 | -1.20% | 2.26x |
| 6 | ALGO/USD | 48.337 | 0.09458 | +0.19% | 1.56x |
| 7 | CC/USD | 47.362 | 0.0719 | -0.06% | 0.09x |
| 8 | UNI/USD | 44.011 | 3.9999 | -0.36% | 0.51x |
| 9 | PIEVERSE/USD | 41.705 | 4.9697 | +0.85% | 3.10x |
| 10 | TRX/USD | 40.159 | 0.278148 | +0.07% | 1.25x |
| 11 | HBAR/USD | 34.847 | 0.04751 | -0.08% | 0.73x |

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

- Persisted scans: 4104; predictions: 39421; observations: 2482964.
- Matured sampled outcomes across 1/6/24/48h: 116978; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49279424509 · **Generation:** 4104 · **Legacy run:** 49279424509
**Main quote time:** 2026-12-14T11:51:51.821443+00:00 · **Legacy report time:** 2026-12-14T11:52:29.340640+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00721 | 73.43 | -0.96% | 1.15x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 2 | PIEVERSE/USD | 4.9697 | 60.93 | +0.85% | 3.10x | STRONG 85/100 | HIGH 60/100 | Watch |
| 3 | STRK/USD | 0.03928 | 58.86 | -1.20% | 2.26x | MODERATE 59/100 | HIGH 65/100 | Do nothing |
| 4 | WLFI/USD | 0.00686 | 55.32 | +0.15% | 0.30x | WEAK 38/100 | EXTREME 94/100 | Do nothing |
| 5 | HYPE/USD | 61.78 | 55.27 | +0.19% | 0.72x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.09458 | 54.90 | +0.19% | 1.56x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 150.6998 | 50.09 | -0.35% | 0.85x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | TRX/USD | 0.278148 | 42.99 | +0.07% | 1.25x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 9 | CC/USD | 0.0719 | 38.02 | -0.06% | 0.09x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | UNI/USD | 3.9999 | 37.35 | -0.36% | 0.51x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HBAR/USD | 0.04751 | 31.68 | -0.08% | 0.73x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
