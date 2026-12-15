# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T05:39:07.533194+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49472087821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9c74fe32da28c93b0b6b0b0e1d736426c113d2ad (atomic ledger/results publication)
**Ledger generation:** 4211 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0078 | 78.423 | 74.229 | +7.29% | +0.91% | 0.96x | 25.7 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | QNT/USD | 114.93 | 66.293 | 64.844 | +3.36% | +0.03% | 1.13x | 6.1 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.08588 | 56.896 | 61.768 | +5.61% | -0.60% | 0.81x | 19.8 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.09247 | 52.426 | 50.832 | +1.62% | +1.15% | 0.58x | 7.6 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XMR/USD | 354.42 | 46.124 | 49.050 | +0.34% | -0.49% | 0.95x | 16.7 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03465 | 45.658 | 50.500 | +0.70% | -0.54% | 0.79x | 2.9 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | ARB/USD | 0.0974 | 45.406 | 31.431 | +0.52% | -0.20% | 15.56x | 20.6 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TIA/USD | 0.2266 | 43.775 | 30.962 | +0.44% | -0.44% | 5.23x | 8.8 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XAUT/USD | 3677.4 | 42.416 | 38.713 | +0.83% | -0.23% | 1.49x | 0.3 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1008 | 40.657 | 47.297 | +1.31% | +0.00% | 0.34x | 9.9 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SAPIEN/USD | 0.03941 | 30.312 | 38.761 | +2.58% | -4.69% | 2.89x | 22.9 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | FET/USD | 0.0827 | 26.126 | 29.320 | +0.98% | -0.48% | 0.92x | 24.2 | 2026-12-15T05:38:59.563250+00:00 | Not calibrated | WEAK 8/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 74.229 | 0.0078 | +0.91% | 0.96x |
| 2 | QNT/USD | 64.844 | 114.93 | +0.03% | 1.13x |
| 3 | TRUST/USD | 61.768 | 0.08588 | -0.60% | 0.81x |
| 4 | ALGO/USD | 50.832 | 0.09247 | +1.15% | 0.58x |
| 5 | NIGHT/USD | 50.500 | 0.03465 | -0.54% | 0.79x |
| 6 | XMR/USD | 49.050 | 354.42 | -0.49% | 0.95x |
| 7 | ENA/USD | 47.297 | 0.1008 | +0.00% | 0.34x |
| 8 | SAPIEN/USD | 38.761 | 0.03941 | -4.69% | 2.89x |
| 9 | XAUT/USD | 38.713 | 3677.4 | -0.23% | 1.49x |
| 10 | ARB/USD | 31.431 | 0.0974 | -0.20% | 15.56x |
| 11 | TIA/USD | 30.962 | 0.2266 | -0.44% | 5.23x |
| 12 | FET/USD | 29.320 | 0.0827 | -0.48% | 0.92x |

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

- Persisted scans: 4211; predictions: 40472; observations: 2547368.
- Matured sampled outcomes across 1/6/24/48h: 120800; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49472087821 · **Generation:** 4211 · **Legacy run:** 49472087821
**Main quote time:** 2026-12-15T05:39:07.533194+00:00 · **Legacy report time:** 2026-12-15T05:39:38.485742+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0078 | 78.42 | +0.91% | 0.96x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 2 | QNT/USD | 114.93 | 66.29 | +0.03% | 1.13x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | TRUST/USD | 0.08588 | 56.90 | -0.60% | 0.81x | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | ALGO/USD | 0.09247 | 52.43 | +1.15% | 0.58x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | XMR/USD | 354.42 | 46.12 | -0.49% | 0.95x | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | NIGHT/USD | 0.03465 | 45.66 | -0.54% | 0.79x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 7 | ARB/USD | 0.0974 | 45.41 | -0.20% | 15.56x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 8 | TIA/USD | 0.2266 | 43.77 | -0.44% | 5.23x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 9 | XAUT/USD | 3677.4 | 42.42 | -0.23% | 1.49x | WEAK 41/100 | HIGH 66/100 | Watch |
| 10 | ENA/USD | 0.1008 | 40.66 | +0.00% | 0.34x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 11 | SAPIEN/USD | 0.03941 | 30.31 | -4.69% | 2.89x | WEAK 35/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | FET/USD | 0.0827 | 26.13 | -0.48% | 0.92x | WEAK 8/100 | EXTREME 85/100 | Do nothing |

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
