# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:58:57.544382+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48540122716
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72f3d88bc1ea29eab4e837ee1782d3049ed169d7 (atomic ledger/results publication)
**Ledger generation:** 3673 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRN/USD | 0.118878 | 84.600 | 75.074 | +4.37% | -1.09% | 8.56x | 17.2 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | FET/USD | 0.0909 | 81.322 | 65.218 | +4.60% | +1.00% | 2.11x | 22.1 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 25.899 | 71.770 | 79.582 | +4.20% | +0.16% | 0.14x | 8.9 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07862 | 67.040 | 44.805 | +2.24% | +1.95% | 2.25x | 16.5 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 797.14 | 58.590 | 54.256 | +0.31% | +0.49% | 1.19x | 5.8 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TAO/USD | 151.4521 | 54.458 | 59.212 | +0.88% | +0.27% | 0.39x | 4.0 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4847 | 50.335 | 48.109 | +3.20% | +0.27% | 1.09x | 14.2 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | DOT/USD | 0.545 | 45.131 | 52.598 | +1.21% | +0.24% | 0.13x | 1.8 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CAP/USD | 0.094201 | 43.650 | 44.051 | +1.14% | -0.94% | 1.43x | 12.1 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02436 | 35.846 | 41.614 | +1.80% | +0.20% | 0.32x | 8.2 | 2026-12-10T11:58:50.063216+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 79.582 | 25.899 | +0.16% | 0.14x |
| 2 | STRN/USD | 75.074 | 0.118878 | -1.09% | 8.56x |
| 3 | FET/USD | 65.218 | 0.0909 | +1.00% | 2.11x |
| 4 | TAO/USD | 59.212 | 151.4521 | +0.27% | 0.39x |
| 5 | ZEC/USD | 54.256 | 797.14 | +0.49% | 1.19x |
| 6 | DOT/USD | 52.598 | 0.545 | +0.24% | 0.13x |
| 7 | PEARL/USD | 48.109 | 1.4847 | +0.27% | 1.09x |
| 8 | TRUST/USD | 44.805 | 0.07862 | +1.95% | 2.25x |
| 9 | CAP/USD | 44.051 | 0.094201 | -0.94% | 1.43x |
| 10 | XDC/USD | 41.614 | 0.02436 | +0.20% | 0.32x |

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

- Persisted scans: 3673; predictions: 34482; observations: 2224918.
- Matured sampled outcomes across 1/6/24/48h: 97268; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48540122716 · **Generation:** 3673 · **Legacy run:** 48540122716
**Main quote time:** 2026-12-10T11:58:57.544382+00:00 · **Legacy report time:** 2026-12-10T11:59:29.568514+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.118878 | 84.60 | -1.09% | 8.56x | MODERATE 67/100 | VERY_HIGH 71/100 | Watch |
| 2 | FET/USD ⭐ | 0.0909 | 81.32 | +1.00% | 2.11x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 3 | VVV/USD | 25.899 | 71.77 | +0.16% | 0.14x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.07862 | 67.04 | +1.95% | 2.25x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 797.14 | 58.59 | +0.49% | 1.19x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD | 151.4521 | 54.46 | +0.27% | 0.39x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4847 | 50.34 | +0.27% | 1.09x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 8 | DOT/USD | 0.545 | 45.13 | +0.24% | 0.13x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | CAP/USD | 0.094201 | 43.65 | -0.94% | 1.43x | WEAK 37/100 | HIGH 67/100 | Watch |
| 10 | XDC/USD | 0.02436 | 35.85 | +0.20% | 0.32x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0906 | 85.84 | +1.00% | 2.11x | 6631 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.4843 | 62.94 | +0.27% | 1.09x | 3997 | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRUST/USD ⭐ | 0.07843 | 61.15 | +1.95% | 2.25x | 6322 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 796.94 | 45.28 | +0.49% | 1.19x | 30786 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** FET/USD, TRUST/USD, ZEC/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
