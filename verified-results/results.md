# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T10:38:46.253930+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49519981300
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74d5e6dc0c205cbddb21d018b573b7de872cb9e5 (atomic ledger/results publication)
**Ledger generation:** 4232 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09607 | 86.023 | 84.544 | +5.57% | +0.96% | 0.67x | 7.3 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | MON/USD | 0.00793 | 84.263 | 73.508 | +9.08% | +0.38% | 1.89x | 25.2 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | SAPIEN/USD | 0.04296 | 75.952 | 71.042 | +11.82% | +2.09% | 0.44x | 11.6 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ADA/USD | 0.120003 | 72.819 | 57.857 | +1.95% | -0.01% | 3.17x | 5.2 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 4.826 | 67.234 | 68.849 | +4.39% | +0.73% | 0.47x | 8.3 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.0357 | 63.518 | 75.706 | +3.75% | -1.25% | 0.41x | 2.8 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07273 | 63.414 | 64.761 | +3.97% | +0.28% | 0.73x | 1.4 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8152 | 60.781 | 44.371 | +0.59% | +0.28% | 2.94x | 6.3 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 147.5814 | 59.710 | 66.703 | +2.25% | -0.15% | 0.38x | 8.1 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | QNT/USD | 113.79 | 58.501 | 58.342 | +2.34% | +0.09% | 0.97x | 5.3 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | STRK/USD | 0.04245 | 43.840 | 35.266 | +0.28% | +0.02% | 1.85x | 18.9 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003031 | 42.576 | 40.665 | +1.61% | +0.17% | 1.11x | 6.6 | 2026-12-15T10:38:38.030325+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 84.544 | 0.09607 | +0.96% | 0.67x |
| 2 | NIGHT/USD | 75.706 | 0.0357 | -1.25% | 0.41x |
| 3 | MON/USD | 73.508 | 0.00793 | +0.38% | 1.89x |
| 4 | SAPIEN/USD | 71.042 | 0.04296 | +2.09% | 0.44x |
| 5 | INJ/USD | 68.849 | 4.826 | +0.73% | 0.47x |
| 6 | TAO/USD | 66.703 | 147.5814 | -0.15% | 0.38x |
| 7 | CC/USD | 64.761 | 0.07273 | +0.28% | 0.73x |
| 8 | QNT/USD | 58.342 | 113.79 | +0.09% | 0.97x |
| 9 | ADA/USD | 57.857 | 0.120003 | -0.01% | 3.17x |
| 10 | UNI/USD | 44.371 | 3.8152 | +0.28% | 2.94x |
| 11 | PENGU/USD | 40.665 | 0.003031 | +0.17% | 1.11x |
| 12 | STRK/USD | 35.266 | 0.04245 | +0.02% | 1.85x |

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

- Persisted scans: 4232; predictions: 40696; observations: 2559992.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36879. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49519981300 · **Generation:** 4232 · **Legacy run:** 49519981300
**Main quote time:** 2026-12-15T10:38:46.253930+00:00 · **Legacy report time:** 2026-12-15T10:39:13.758938+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09607 | 86.02 | +0.96% | 0.67x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 2 | MON/USD ⭐ | 0.00793 | 84.26 | +0.38% | 1.89x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 3 | SAPIEN/USD | 0.04296 | 75.95 | +2.09% | 0.44x | MODERATE 63/100 | VERY_HIGH 81/100 | Watch |
| 4 | ADA/USD | 0.120003 | 72.82 | -0.01% | 3.17x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 4.826 | 67.23 | +0.73% | 0.47x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD | 0.0357 | 63.52 | -1.25% | 0.41x | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | CC/USD | 0.07273 | 63.41 | +0.28% | 0.73x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 3.8152 | 60.78 | +0.28% | 2.94x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 147.5814 | 59.71 | -0.15% | 0.38x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | QNT/USD | 113.79 | 58.50 | +0.09% | 0.97x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | STRK/USD | 0.04245 | 43.84 | +0.02% | 1.85x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | PENGU/USD | 0.003031 | 42.58 | +0.17% | 1.11x | MODERATE 46/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00793 | 81.35 | +0.38% | 1.89x | 7262 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
