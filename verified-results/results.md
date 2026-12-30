# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T03:39:28.083558+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52672052615
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** adf73d2a7b0ae0ecc450714db3416adb473ae497 (atomic ledger/results publication)
**Ledger generation:** 5890 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09287 | 77.154 | 77.221 | +3.67% | -0.83% | 1.41x | 1.1 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06344 | 76.456 | 82.308 | +8.11% | +0.13% | 0.35x | 18.9 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003413 | 68.412 | 70.243 | +4.15% | -0.09% | 0.86x | 5.9 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TAO/USD | 179.5442 | 66.490 | 62.448 | +1.36% | -1.01% | 1.91x | 4.1 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 53/100 | HIGH 65/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04218 | 64.076 | 63.688 | +3.36% | +0.19% | 0.94x | 9.5 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1542.62 | 62.192 | 57.606 | +0.42% | -0.30% | 1.61x | 0.6 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 874.52 | 53.719 | 60.947 | +1.12% | -0.47% | 0.51x | 3.8 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | VVV/USD | 36.326 | 53.416 | 62.959 | +1.88% | -0.39% | 0.24x | 10.5 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 65.34 | 52.609 | 60.286 | +0.86% | +0.09% | 0.19x | 1.5 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AKT/USD | 0.3511 | 40.074 | 28.181 | +0.40% | -0.62% | 3.11x | 11.4 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | ENSO/USD | 0.3224 | 33.638 | 38.492 | +2.22% | -0.71% | 0.87x | 15.5 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | WEAK 17/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | PAXG/USD | 3532.13 | 29.708 | 36.389 | +0.31% | -0.09% | 0.38x | 1.7 | 2026-12-30T03:39:22.355498+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 82.308 | 0.06344 | +0.13% | 0.35x |
| 2 | CC/USD | 77.221 | 0.09287 | -0.83% | 1.41x |
| 3 | PENGU/USD | 70.243 | 0.003413 | -0.09% | 0.86x |
| 4 | NIGHT/USD | 63.688 | 0.04218 | +0.19% | 0.94x |
| 5 | VVV/USD | 62.959 | 36.326 | -0.39% | 0.24x |
| 6 | TAO/USD | 62.448 | 179.5442 | -1.01% | 1.91x |
| 7 | ZEC/USD | 60.947 | 874.52 | -0.47% | 0.51x |
| 8 | HYPE/USD | 60.286 | 65.34 | +0.09% | 0.19x |
| 9 | ETH/USD | 57.606 | 1542.62 | -0.30% | 1.61x |
| 10 | ENSO/USD | 38.492 | 0.3224 | -0.71% | 0.87x |
| 11 | PAXG/USD | 36.389 | 3532.13 | -0.09% | 0.38x |
| 12 | AKT/USD | 28.181 | 0.3511 | -0.62% | 3.11x |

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

- Persisted scans: 5890; predictions: 56712; observations: 3557028.
- Matured sampled outcomes across 1/6/24/48h: 172803; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52672052615 · **Generation:** 5890 · **Legacy run:** 52672052615
**Main quote time:** 2026-12-30T03:39:28.083558+00:00 · **Legacy report time:** 2026-12-30T03:40:12.121489+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09287 | 77.15 | -0.83% | 1.41x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.06344 | 76.46 | +0.13% | 0.35x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 3 | PENGU/USD | 0.003413 | 68.41 | -0.09% | 0.86x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | TAO/USD | 179.5442 | 66.49 | -1.01% | 1.91x | MODERATE 53/100 | HIGH 65/100 | Watch |
| 5 | NIGHT/USD | 0.04218 | 64.08 | +0.19% | 0.94x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1542.62 | 62.19 | -0.30% | 1.61x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 874.52 | 53.72 | -0.47% | 0.51x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | VVV/USD | 36.326 | 53.42 | -0.39% | 0.24x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | HYPE/USD | 65.34 | 52.61 | +0.09% | 0.19x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | AKT/USD | 0.3511 | 40.07 | -0.62% | 3.11x | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |
| 11 | ENSO/USD | 0.3224 | 33.64 | -0.71% | 0.87x | WEAK 17/100 | EXTREME 86/100 | Do nothing |
| 12 | PAXG/USD | 3532.13 | 29.71 | -0.09% | 0.38x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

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
