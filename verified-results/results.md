# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T18:54:08.867560+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48378507344
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3bcf67c3a12f0abd64f9b211b46d17f901fb55e4 (atomic ledger/results publication)
**Ledger generation:** 3577 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50892.6 | 99.698 | 99.990 | +7.61% | -0.21% | 1.07x | 0.0 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ETH/USD | 1510.15 | 90.972 | 94.940 | +5.72% | -0.26% | 0.74x | 0.3 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SOL/USD | 62.44 | 90.816 | 86.572 | +4.62% | +0.18% | 1.34x | 1.6 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.21 | 90.426 | 98.418 | +6.56% | -0.57% | 0.48x | 3.2 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LINK/USD | 7.47707 | 85.680 | 71.724 | +2.91% | -0.21% | 2.53x | 7.2 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.07716 | 79.955 | 83.955 | +9.68% | +0.12% | 0.54x | 14.2 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ADA/USD | 0.131185 | 76.811 | 72.742 | +2.87% | -0.37% | 1.59x | 4.7 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AERO/USD | 0.3348 | 74.846 | 75.653 | +7.34% | -0.30% | 1.07x | 6.0 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | LTC/USD | 35.9 | 74.121 | 72.280 | +2.75% | -0.22% | 1.30x | 2.8 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.049318 | 73.878 | 65.970 | +1.64% | -0.38% | 1.98x | 1.0 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.81577 | 72.597 | 78.281 | +3.46% | -0.23% | 0.54x | 1.8 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | VVV/USD | 24.164 | 65.824 | 76.355 | +5.07% | -0.59% | 0.24x | 8.7 | 2026-12-09T18:54:03.023621+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50892.6 | -0.21% | 1.07x |
| 2 | HYPE/USD | 98.418 | 63.21 | -0.57% | 0.48x |
| 3 | ETH/USD | 94.940 | 1510.15 | -0.26% | 0.74x |
| 4 | SOL/USD | 86.572 | 62.44 | +0.18% | 1.34x |
| 5 | TRUST/USD | 83.955 | 0.07716 | +0.12% | 0.54x |
| 6 | XRP/USD | 78.281 | 0.81577 | -0.23% | 0.54x |
| 7 | VVV/USD | 76.355 | 24.164 | -0.59% | 0.24x |
| 8 | AERO/USD | 75.653 | 0.3348 | -0.30% | 1.07x |
| 9 | ADA/USD | 72.742 | 0.131185 | -0.37% | 1.59x |
| 10 | LTC/USD | 72.280 | 35.9 | -0.22% | 1.30x |
| 11 | LINK/USD | 71.724 | 7.47707 | -0.21% | 2.53x |
| 12 | XDG/USD | 65.970 | 0.049318 | -0.38% | 1.98x |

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

- Persisted scans: 3577; predictions: 33652; observations: 2167612.
- Matured sampled outcomes across 1/6/24/48h: 94423; gap abstentions: 36457. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48378507344 · **Generation:** 3577 · **Legacy run:** 48378507344
**Main quote time:** 2026-12-09T18:54:08.867560+00:00 · **Legacy report time:** 2026-12-09T18:54:35.760526+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50892.6 | 99.70 | -0.21% | 1.07x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 2 | ETH/USD | 1510.15 | 90.97 | -0.26% | 0.74x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | SOL/USD ⭐ | 62.44 | 90.82 | +0.18% | 1.34x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 63.21 | 90.43 | -0.57% | 0.48x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | LINK/USD | 7.47707 | 85.68 | -0.21% | 2.53x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | TRUST/USD | 0.07716 | 79.96 | +0.12% | 0.54x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 7 | ADA/USD | 0.131185 | 76.81 | -0.37% | 1.59x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | AERO/USD | 0.3348 | 74.85 | -0.30% | 1.07x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 9 | LTC/USD | 35.9 | 74.12 | -0.22% | 1.30x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.049318 | 73.88 | -0.38% | 1.98x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.81577 | 72.60 | -0.23% | 0.54x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | VVV/USD | 24.164 | 65.82 | -0.59% | 0.24x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 62.42 | 98.67 | +0.18% | 1.34x | 44124 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
