# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T12:59:46.373912+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48550502969
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5338de2bf560aaad2b32cf2b5afbb60c0858aa95 (atomic ledger/results publication)
**Ledger generation:** 3679 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 582; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.317 | 97.356 | 92.377 | +5.88% | -0.23% | 1.61x | 7.6 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | FET/USD | 0.0926 | 85.278 | 83.650 | +6.56% | -0.65% | 1.49x | 10.8 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 3 | AAVE/USD | 94.36 | 75.017 | 62.169 | +1.83% | +0.32% | 2.13x | 4.2 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | APE/USD | 0.05016 | 54.862 | 42.417 | +3.12% | +0.34% | 2.07x | 21.9 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | CAP/USD | 0.096119 | 53.392 | 51.567 | +3.20% | -0.31% | 1.34x | 27.4 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | TAO/USD | 150.5824 | 49.509 | 54.873 | +0.30% | -0.40% | 0.66x | 4.5 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5424 | 43.061 | 48.198 | +0.72% | +0.11% | 0.43x | 3.7 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.3953 | 41.228 | 35.799 | +1.43% | -0.06% | 1.57x | 14.1 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | XDC/USD | 0.02426 | 39.767 | 38.555 | +1.38% | -0.49% | 1.37x | 8.3 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.07883 | 38.624 | 44.680 | +2.51% | -0.91% | 0.85x | 20.3 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | MORPHO/USD | 1.2943 | 26.082 | 33.353 | +0.91% | -0.23% | 0.39x | 10.0 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2507 | 24.936 | 34.816 | +1.09% | -0.28% | 0.15x | 8.0 | 2026-12-10T12:59:39.110882+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.377 | 26.317 | -0.23% | 1.61x |
| 2 | FET/USD | 83.650 | 0.0926 | -0.65% | 1.49x |
| 3 | AAVE/USD | 62.169 | 94.36 | +0.32% | 2.13x |
| 4 | TAO/USD | 54.873 | 150.5824 | -0.40% | 0.66x |
| 5 | CAP/USD | 51.567 | 0.096119 | -0.31% | 1.34x |
| 6 | DOT/USD | 48.198 | 0.5424 | +0.11% | 0.43x |
| 7 | TRUST/USD | 44.680 | 0.07883 | -0.91% | 0.85x |
| 8 | APE/USD | 42.417 | 0.05016 | +0.34% | 2.07x |
| 9 | XDC/USD | 38.555 | 0.02426 | -0.49% | 1.37x |
| 10 | PIEVERSE/USD | 35.799 | 4.3953 | -0.06% | 1.57x |
| 11 | TIA/USD | 34.816 | 0.2507 | -0.28% | 0.15x |
| 12 | MORPHO/USD | 33.353 | 1.2943 | -0.23% | 0.39x |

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

- Persisted scans: 3679; predictions: 34536; observations: 2228395.
- Matured sampled outcomes across 1/6/24/48h: 97429; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48550502969 · **Generation:** 3679 · **Legacy run:** 48550502969
**Main quote time:** 2026-12-10T12:59:46.373912+00:00 · **Legacy report time:** 2026-12-10T13:00:30.323963+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.317 | 97.36 | -0.23% | 1.61x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | FET/USD ⭐ | 0.0926 | 85.28 | -0.65% | 1.49x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | AAVE/USD | 94.36 | 75.02 | +0.32% | 2.13x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | APE/USD | 0.05016 | 54.86 | +0.34% | 2.07x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 5 | CAP/USD | 0.096119 | 53.39 | -0.31% | 1.34x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 6 | TAO/USD | 150.5824 | 49.51 | -0.40% | 0.66x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DOT/USD | 0.5424 | 43.06 | +0.11% | 0.43x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 4.3953 | 41.23 | -0.06% | 1.57x | WEAK 36/100 | VERY_HIGH 72/100 | Watch |
| 9 | XDC/USD | 0.02426 | 39.77 | -0.49% | 1.37x | WEAK 40/100 | HIGH 66/100 | Watch |
| 10 | TRUST/USD | 0.07883 | 38.62 | -0.91% | 0.85x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | MORPHO/USD ⭐ | 1.2943 | 26.08 | -0.23% | 0.39x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | TIA/USD | 0.2507 | 24.94 | -0.28% | 0.15x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0924 | 79.67 | +0.11% | 1.23x | 6787 | STRONG 70/100 | HIGH 68/100 | Watch |
| 2 | MORPHO/USD ⭐ | 1.29556 | 44.41 | +0.38% | 3.24x | 3049 | STRONG 82/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** FET/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
