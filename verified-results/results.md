# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T23:50:10.761572+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48900351818
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3c44b8352a824572132dfdd3c0f043c4453ec68e (atomic ledger/results publication)
**Ledger generation:** 3845 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.63 | 91.061 | 97.410 | +7.22% | +0.18% | 0.27x | 5.2 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.102 | 90.852 | 91.494 | +5.63% | +0.43% | 0.72x | 5.9 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XLM/USD | 0.123909 | 85.076 | 89.801 | +5.64% | +0.03% | 0.51x | 7.3 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02528 | 71.125 | 70.321 | +7.39% | +1.08% | 0.54x | 15.9 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.633 | 63.465 | 82.101 | +11.39% | -2.44% | 0.36x | 0.6 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | AVAX/USD | 5.679 | 60.430 | 45.430 | +1.72% | +0.00% | 6.31x | 1.8 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5776 | 58.611 | 62.054 | +1.30% | +0.24% | 0.53x | 1.7 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XAUT/USD | 3702 | 55.537 | 40.793 | +1.23% | -0.05% | 9.38x | 0.3 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DOT/USD | 0.543 | 49.549 | 45.645 | +1.86% | +0.06% | 1.36x | 3.7 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0472454 | 48.217 | 53.981 | +0.75% | +0.07% | 0.39x | 0.0 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PAXG/USD | 3701.06 | 43.459 | 51.386 | +1.44% | -0.04% | 0.23x | 0.0 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.65207 | 41.254 | 39.162 | +0.47% | +0.04% | 1.19x | 6.4 | 2026-12-11T23:50:03.951203+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.410 | 38.63 | +0.18% | 0.27x |
| 2 | ALGO/USD | 91.494 | 0.102 | +0.43% | 0.72x |
| 3 | XLM/USD | 89.801 | 0.123909 | +0.03% | 0.51x |
| 4 | PEARL/USD | 82.101 | 1.633 | -2.44% | 0.36x |
| 5 | XPL/USD | 70.321 | 0.02528 | +1.08% | 0.54x |
| 6 | SUI/USD | 62.054 | 0.5776 | +0.24% | 0.53x |
| 7 | XDG/USD | 53.981 | 0.0472454 | +0.07% | 0.39x |
| 8 | PAXG/USD | 51.386 | 3701.06 | -0.04% | 0.23x |
| 9 | DOT/USD | 45.645 | 0.543 | +0.06% | 1.36x |
| 10 | AVAX/USD | 45.430 | 5.679 | +0.00% | 6.31x |
| 11 | XAUT/USD | 40.793 | 3702 | -0.05% | 9.38x |
| 12 | AUD/USD | 39.162 | 0.65207 | +0.04% | 1.19x |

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

- Persisted scans: 3845; predictions: 36391; observations: 2327130.
- Matured sampled outcomes across 1/6/24/48h: 104707; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 758 (sampled only; not a success-rate estimate).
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

**Writer:** 48900351818 · **Generation:** 3845 · **Legacy run:** 48900351818
**Main quote time:** 2026-12-11T23:50:10.761572+00:00 · **Legacy report time:** 2026-12-11T23:50:45.189756+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.63 | 91.06 | +0.18% | 0.27x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.102 | 90.85 | +0.43% | 0.72x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | XLM/USD | 0.123909 | 85.08 | +0.03% | 0.51x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | XPL/USD | 0.02528 | 71.12 | +1.08% | 0.54x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 5 | PEARL/USD | 1.633 | 63.47 | -2.44% | 0.36x | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | AVAX/USD | 5.679 | 60.43 | +0.00% | 6.31x | STRONG 75/100 | HIGH 60/100 | Watch |
| 7 | SUI/USD | 0.5776 | 58.61 | +0.24% | 0.53x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | XAUT/USD | 3702 | 55.54 | -0.05% | 9.38x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | DOT/USD | 0.543 | 49.55 | +0.06% | 1.36x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 10 | XDG/USD | 0.0472454 | 48.22 | +0.07% | 0.39x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | PAXG/USD | 3701.06 | 43.46 | -0.04% | 0.23x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AUD/USD | 0.65207 | 41.25 | +0.04% | 1.19x | MODERATE 46/100 | HIGH 62/100 | Watch |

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
