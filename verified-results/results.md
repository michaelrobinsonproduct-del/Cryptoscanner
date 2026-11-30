# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T14:24:40.174369+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46437692972
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** aa61105affd583ce101981aaba2a3c03b1bf7da4 (atomic ledger/results publication)
**Ledger generation:** 2455 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04962 | 79.469 | 72.536 | +5.91% | -1.59% | 2.49x | 6.0 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 755.28 | 69.074 | 57.149 | +0.65% | -0.61% | 5.18x | 4.8 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.07844 | 65.338 | 69.515 | +8.55% | -0.77% | 0.97x | 21.7 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | XNY/USD | 0.004838 | 62.441 | 53.976 | +8.11% | +1.58% | 1.06x | 43.5 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 96/100 | Do nothing | WATCH |
| 5 | 2Z/USD | 0.01659 | 59.364 | 56.760 | +5.80% | +0.36% | 1.08x | 30.2 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | DRV/USD | 0.3795 | 59.313 | 45.528 | +2.26% | +0.28% | 2.24x | 11.6 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 7 | RE/USD | 0.21776 | 53.024 | 68.095 | +9.73% | -3.03% | 1.01x | 20.7 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | WEAK 27/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | ATOM/USD | 1.1799 | 52.890 | 38.314 | +1.58% | -0.08% | 2.56x | 8.5 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.07291 | 52.263 | 65.933 | +6.11% | -2.26% | 0.76x | 16.5 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | WEAK 26/100 | EXTREME 90/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0579151 | 49.108 | 56.690 | +0.83% | -0.04% | 0.26x | 3.1 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SHIB/USD | 3.619e-06 | 45.872 | 34.859 | +0.84% | -0.80% | 5.90x | 8.3 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 12 | FUN/USD | 0.0115 | 42.616 | 41.394 | +1.86% | +0.26% | 0.99x | 8.7 | 2026-11-30T14:24:33.277599+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 72.536 | 0.04962 | -1.59% | 2.49x |
| 2 | USELESS/USD | 69.515 | 0.07844 | -0.77% | 0.97x |
| 3 | RE/USD | 68.095 | 0.21776 | -3.03% | 1.01x |
| 4 | SYRUP/USD | 65.933 | 0.07291 | -2.26% | 0.76x |
| 5 | ZEC/USD | 57.149 | 755.28 | -0.61% | 5.18x |
| 6 | 2Z/USD | 56.760 | 0.01659 | +0.36% | 1.08x |
| 7 | XDG/USD | 56.690 | 0.0579151 | -0.04% | 0.26x |
| 8 | XNY/USD | 53.976 | 0.004838 | +1.58% | 1.06x |
| 9 | DRV/USD | 45.528 | 0.3795 | +0.28% | 2.24x |
| 10 | FUN/USD | 41.394 | 0.0115 | +0.26% | 0.99x |
| 11 | ATOM/USD | 38.314 | 1.1799 | -0.08% | 2.56x |
| 12 | SHIB/USD | 34.859 | 3.619e-06 | -0.80% | 5.90x |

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

- Persisted scans: 2455; predictions: 21803; observations: 1487501.
- Matured sampled outcomes across 1/6/24/48h: 56357; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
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

**Writer:** 46437692972 · **Generation:** 2455 · **Legacy run:** 46437692972
**Main quote time:** 2026-11-30T14:24:40.174369+00:00 · **Legacy report time:** 2026-11-30T14:25:45.292444+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04962 | 79.47 | -1.59% | 2.49x | STRONG 80/100 | VERY_HIGH 70/100 | Do nothing |
| 2 | ZEC/USD ⭐ | 755.28 | 69.07 | -0.61% | 5.18x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | USELESS/USD | 0.07844 | 65.34 | -0.77% | 0.97x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 4 | XNY/USD ⭐ | 0.004838 | 62.44 | +1.58% | 1.06x | MODERATE 61/100 | EXTREME 96/100 | Do nothing |
| 5 | 2Z/USD | 0.01659 | 59.36 | +0.36% | 1.08x | MODERATE 55/100 | EXTREME 86/100 | Do nothing |
| 6 | DRV/USD | 0.3795 | 59.31 | +0.28% | 2.24x | STRONG 80/100 | HIGH 66/100 | Watch |
| 7 | RE/USD | 0.21776 | 53.02 | -3.03% | 1.01x | WEAK 27/100 | EXTREME 89/100 | Do nothing |
| 8 | ATOM/USD ⭐ | 1.1799 | 52.89 | -0.08% | 2.56x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 9 | SYRUP/USD | 0.07291 | 52.26 | -2.26% | 0.76x | WEAK 26/100 | EXTREME 90/100 | Do nothing |
| 10 | XDG/USD | 0.0579151 | 49.11 | -0.04% | 0.26x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SHIB/USD | 3.619e-06 | 45.87 | -0.80% | 5.90x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 12 | FUN/USD | 0.0115 | 42.62 | +0.26% | 0.99x | MODERATE 51/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05038 | 80.87 | +4.12% | 1.03x | 4966 | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 2 | XNY/USD ⭐ | 0.004834 | 73.43 | +1.64% | 2.17x | 1853 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD ⭐ | 756.72 | 51.25 | +0.81% | 1.44x | 24052 | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | DOT/USD | 0.6362 | 50.48 | +0.24% | 1.98x | 8064 | STRONG 70/100 | HIGH 60/100 | Watch |
| 5 | ATOM/USD ⭐ | 1.1803 | 43.17 | +0.31% | 1.19x | 2553 | MODERATE 62/100 | VERY_HIGH 80/100 | Watch |
| 6 | AAVE/USD | 92.1 | 40.02 | +0.23% | 1.28x | 3571 | MODERATE 55/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SKY/USD, ZEC/USD, XNY/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
