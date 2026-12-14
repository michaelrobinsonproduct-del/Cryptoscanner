# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T16:22:54.648173+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49333230897
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b67d8b4675e65cc7f9467c68450379168e4db2f6 (atomic ledger/results publication)
**Ledger generation:** 4131 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 156.5277 | 92.422 | 90.467 | +5.57% | +0.83% | 0.78x | 7.0 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.9 | 75.141 | 69.928 | +2.36% | +0.66% | 1.19x | 3.2 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7784 | 66.378 | 69.600 | +6.24% | +0.14% | 0.61x | 16.7 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | UNI/USD | 4.0151 | 66.081 | 48.477 | +1.50% | +0.52% | 3.25x | 4.8 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.00744 | 65.978 | 72.155 | +10.06% | -1.85% | 1.31x | 27.0 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | BASED/USD | 0.04395 | 58.064 | 66.602 | +8.14% | -0.34% | 0.32x | 18.2 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.02676 | 53.067 | 42.684 | +1.79% | +1.13% | 1.48x | 7.5 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SOL/USD | 57.69 | 49.681 | 56.436 | +0.45% | +0.30% | 0.18x | 3.5 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.278931 | 49.238 | 42.880 | +0.99% | -0.01% | 1.64x | 1.2 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ARB/USD | 0.1019 | 45.048 | 52.872 | +3.24% | +0.20% | 0.12x | 9.8 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1027 | 44.339 | 49.649 | +1.99% | +0.88% | 0.03x | 9.8 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5591 | 33.394 | 34.477 | +0.50% | +0.45% | 0.67x | 3.6 | 2026-12-14T16:22:45.886046+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 90.467 | 156.5277 | +0.83% | 0.78x |
| 2 | MON/USD | 72.155 | 0.00744 | -1.85% | 1.31x |
| 3 | HYPE/USD | 69.928 | 62.9 | +0.66% | 1.19x |
| 4 | TRUMP/USD | 69.600 | 0.7784 | +0.14% | 0.61x |
| 5 | BASED/USD | 66.602 | 0.04395 | -0.34% | 0.32x |
| 6 | SOL/USD | 56.436 | 57.69 | +0.30% | 0.18x |
| 7 | ARB/USD | 52.872 | 0.1019 | +0.20% | 0.12x |
| 8 | ENA/USD | 49.649 | 0.1027 | +0.88% | 0.03x |
| 9 | UNI/USD | 48.477 | 4.0151 | +0.52% | 3.25x |
| 10 | TRX/USD | 42.880 | 0.278931 | -0.01% | 1.64x |
| 11 | XPL/USD | 42.684 | 0.02676 | +1.13% | 1.48x |
| 12 | DOT/USD | 34.477 | 0.5591 | +0.45% | 0.67x |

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

- Persisted scans: 4131; predictions: 39744; observations: 2499217.
- Matured sampled outcomes across 1/6/24/48h: 117965; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49333230897 · **Generation:** 4131 · **Legacy run:** 49333230897
**Main quote time:** 2026-12-14T16:22:54.648173+00:00 · **Legacy report time:** 2026-12-14T16:24:12.396279+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 156.5277 | 92.42 | +0.83% | 0.78x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.9 | 75.14 | +0.66% | 1.19x | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD | 0.7784 | 66.38 | +0.14% | 0.61x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 4 | UNI/USD | 4.0151 | 66.08 | +0.52% | 3.25x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.00744 | 65.98 | -1.85% | 1.31x | WEAK 43/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | BASED/USD | 0.04395 | 58.06 | -0.34% | 0.32x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 7 | XPL/USD | 0.02676 | 53.07 | +1.13% | 1.48x | STRONG 72/100 | HIGH 60/100 | Watch |
| 8 | SOL/USD | 57.69 | 49.68 | +0.30% | 0.18x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.278931 | 49.24 | -0.01% | 1.64x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 10 | ARB/USD | 0.1019 | 45.05 | +0.20% | 0.12x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 11 | ENA/USD | 0.1027 | 44.34 | +0.88% | 0.03x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.5591 | 33.39 | +0.45% | 0.67x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.84 | 75.51 | +0.66% | 1.19x | 12289 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
