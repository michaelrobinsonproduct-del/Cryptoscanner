# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T06:09:34.899074+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48484417907
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** de516d1fdbe39985dc5095afc925607051cb8119 (atomic ledger/results publication)
**Ledger generation:** 3640 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.432 | 75.100 | 63.817 | +2.32% | +0.16% | 2.05x | 7.1 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5428 | 66.126 | 49.836 | +0.80% | +0.26% | 3.95x | 1.8 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 151.99 | 65.143 | 61.618 | +1.24% | +0.60% | 1.05x | 4.2 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.08049 | 64.761 | 68.322 | +4.67% | +0.74% | 0.27x | 13.7 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 36 | 58.495 | 55.560 | +0.28% | +0.34% | 1.13x | 2.8 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XMR/USD | 359.11 | 50.741 | 54.339 | +0.52% | -0.94% | 1.11x | 8.7 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1007 | 46.405 | 53.528 | +0.50% | -0.59% | 0.58x | 9.9 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ZAMA/USD | 0.04136 | 40.390 | 38.148 | +1.75% | -0.43% | 1.44x | 9.7 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | FET/USD | 0.0878 | 37.421 | 41.740 | +1.04% | +0.00% | 0.57x | 22.8 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.0247 | 34.963 | 35.264 | +0.53% | -0.48% | 1.21x | 8.1 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | SUSHI/USD | 0.1294 | 33.171 | 40.652 | +3.03% | +0.00% | 0.25x | 23.2 | 2026-12-10T06:09:28.599324+00:00 | Not calibrated | WEAK 27/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 68.322 | 0.08049 | +0.74% | 0.27x |
| 2 | VVV/USD | 63.817 | 25.432 | +0.16% | 2.05x |
| 3 | TAO/USD | 61.618 | 151.99 | +0.60% | 1.05x |
| 4 | LTC/USD | 55.560 | 36 | +0.34% | 1.13x |
| 5 | XMR/USD | 54.339 | 359.11 | -0.94% | 1.11x |
| 6 | ENA/USD | 53.528 | 0.1007 | -0.59% | 0.58x |
| 7 | DOT/USD | 49.836 | 0.5428 | +0.26% | 3.95x |
| 8 | FET/USD | 41.740 | 0.0878 | +0.00% | 0.57x |
| 9 | SUSHI/USD | 40.652 | 0.1294 | +0.00% | 0.25x |
| 10 | ZAMA/USD | 38.148 | 0.04136 | -0.43% | 1.44x |
| 11 | XPL/USD | 35.264 | 0.0247 | -0.48% | 1.21x |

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

- Persisted scans: 3640; predictions: 34238; observations: 2205286.
- Matured sampled outcomes across 1/6/24/48h: 96399; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48484417907 · **Generation:** 3640 · **Legacy run:** 48484417907
**Main quote time:** 2026-12-10T06:09:34.899074+00:00 · **Legacy report time:** 2026-12-10T06:10:16.397842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.432 | 75.10 | +0.16% | 2.05x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | DOT/USD | 0.5428 | 66.13 | +0.26% | 3.95x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 151.99 | 65.14 | +0.60% | 1.05x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | TRUST/USD | 0.08049 | 64.76 | +0.74% | 0.27x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD | 36 | 58.50 | +0.34% | 1.13x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | XMR/USD | 359.11 | 50.74 | -0.94% | 1.11x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | ENA/USD | 0.1007 | 46.41 | -0.59% | 0.58x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ZAMA/USD | 0.04136 | 40.39 | -0.43% | 1.44x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 9 | FET/USD | 0.0878 | 37.42 | +0.00% | 0.57x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | XPL/USD | 0.0247 | 34.96 | -0.48% | 1.21x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | SUSHI/USD | 0.1294 | 33.17 | +0.00% | 0.25x | WEAK 27/100 | EXTREME 94/100 | Do nothing |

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
