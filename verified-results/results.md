# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T06:53:59.181234+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48246817460
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6df6c62f872822f23b39041ef690a651022b65b (atomic ledger/results publication)
**Ledger generation:** 3511 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47595.5 | 74.173 | 59.455 | +0.64% | -0.06% | 2.77x | 0.0 | 2026-12-09T06:53:53.711837+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1162 | 60.337 | 67.583 | +7.49% | -1.20% | 0.87x | 17.2 | 2026-12-09T06:53:53.711837+00:00 | Not calibrated | WEAK 30/100 | EXTREME 90/100 | Do nothing | WATCH |
| 3 | SYRUP/USD | 0.07691 | 46.609 | 42.375 | +2.57% | +0.22% | 1.31x | 14.3 | 2026-12-09T06:53:53.711837+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07374 | 45.026 | 67.066 | +4.82% | -8.18% | 1.30x | 23.1 | 2026-12-09T06:53:53.711837+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | APE/USD | 0.04239 | 44.029 | 59.970 | +5.26% | -2.85% | 0.83x | 18.8 | 2026-12-09T06:53:53.711837+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | W/USD | 0.007146 | 38.858 | 35.325 | +1.45% | -0.81% | 1.76x | 11.2 | 2026-12-09T06:53:53.711837+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 67.583 | 0.1162 | -1.20% | 0.87x |
| 2 | TRUST/USD | 67.066 | 0.07374 | -8.18% | 1.30x |
| 3 | APE/USD | 59.970 | 0.04239 | -2.85% | 0.83x |
| 4 | XBT/USD | 59.455 | 47595.5 | -0.06% | 2.77x |
| 5 | SYRUP/USD | 42.375 | 0.07691 | +0.22% | 1.31x |
| 6 | W/USD | 35.325 | 0.007146 | -0.81% | 1.76x |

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

- Persisted scans: 3511; predictions: 32867; observations: 2128243.
- Matured sampled outcomes across 1/6/24/48h: 92961; gap abstentions: 35593. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48246817460 · **Generation:** 3511 · **Legacy run:** 48246817460
**Main quote time:** 2026-12-09T06:53:59.181234+00:00 · **Legacy report time:** 2026-12-09T06:54:31.812053+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47595.5 | 74.17 | -0.06% | 2.77x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | PONS/USD | 0.1162 | 60.34 | -1.20% | 0.87x | WEAK 30/100 | EXTREME 90/100 | Do nothing |
| 3 | SYRUP/USD ⭐ | 0.07691 | 46.61 | +0.22% | 1.31x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 4 | TRUST/USD | 0.07374 | 45.03 | -8.18% | 1.30x | WEAK 23/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | APE/USD | 0.04239 | 44.03 | -2.85% | 0.83x | WEAK 22/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | W/USD | 0.007146 | 38.86 | -0.81% | 1.76x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.0774 | 56.85 | +0.22% | 1.31x | 1838 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
