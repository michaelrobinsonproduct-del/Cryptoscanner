# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T10:18:14.995283+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52498836938
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a327a8521a3788f8d0fe20664d6f76dc12ecf094 (atomic ledger/results publication)
**Ledger generation:** 5788 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09599 | 107.051 | 88.436 | +8.46% | +0.72% | 9.67x | 3.1 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 38.51 | 79.241 | 84.014 | +4.89% | +0.51% | 0.27x | 10.4 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2278 | 74.969 | 60.507 | +0.98% | -0.11% | 4.69x | 2.7 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5574 | 68.898 | 53.808 | +0.25% | +0.02% | 49.51x | 1.8 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEREBRO/USD | 0.02272 | 58.751 | 53.798 | +8.76% | -0.83% | 1.91x | 44.1 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | WEAK 34/100 | EXTREME 95/100 | Do nothing | WATCH |
| 6 | LTC/USD | 39.97 | 58.637 | 56.385 | +0.38% | +0.08% | 1.19x | 2.5 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.3166 | 57.071 | 67.644 | +7.58% | -0.22% | 0.05x | 19.0 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | AKE/USD | 0.00039661 | 54.402 | 63.432 | +6.68% | -0.60% | 0.40x | 27.2 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.003273 | 48.823 | 51.940 | +3.22% | +0.52% | 0.43x | 6.1 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10809 | 42.826 | 50.382 | +1.39% | -0.68% | 0.58x | 8.3 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | KMNO/USD | 0.01852 | 42.354 | 61.060 | +5.41% | -2.89% | 0.58x | 16.2 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | WEAK 21/100 | EXTREME 98/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.72043 | 41.777 | 42.417 | +0.32% | -0.14% | 1.01x | 6.4 | 2026-12-29T10:18:08.527073+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.436 | 0.09599 | +0.72% | 9.67x |
| 2 | VVV/USD | 84.014 | 38.51 | +0.51% | 0.27x |
| 3 | GRASS/USD | 67.644 | 0.3166 | -0.22% | 0.05x |
| 4 | AKE/USD | 63.432 | 0.00039661 | -0.60% | 0.40x |
| 5 | KMNO/USD | 61.060 | 0.01852 | -2.89% | 0.58x |
| 6 | NEAR/USD | 60.507 | 2.2278 | -0.11% | 4.69x |
| 7 | LTC/USD | 56.385 | 39.97 | +0.08% | 1.19x |
| 8 | SUI/USD | 53.808 | 0.5574 | +0.02% | 49.51x |
| 9 | ZEREBRO/USD | 53.798 | 0.02272 | -0.83% | 1.91x |
| 10 | PENGU/USD | 51.940 | 0.003273 | +0.52% | 0.43x |
| 11 | ALGO/USD | 50.382 | 0.10809 | -0.68% | 0.58x |
| 12 | DGAI/USD | 42.417 | 0.72043 | -0.14% | 1.01x |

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

- Persisted scans: 5788; predictions: 55548; observations: 3495360.
- Matured sampled outcomes across 1/6/24/48h: 169102; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52498836938 · **Generation:** 5788 · **Legacy run:** 52498836938
**Main quote time:** 2026-12-29T10:18:14.995283+00:00 · **Legacy report time:** 2026-12-29T10:18:44.991707+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09599 | 107.05 | +0.72% | 9.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 38.51 | 79.24 | +0.51% | 0.27x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 2.2278 | 74.97 | -0.11% | 4.69x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.5574 | 68.90 | +0.02% | 49.51x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | ZEREBRO/USD | 0.02272 | 58.75 | -0.83% | 1.91x | WEAK 34/100 | EXTREME 95/100 | Do nothing |
| 6 | LTC/USD | 39.97 | 58.64 | +0.08% | 1.19x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | GRASS/USD | 0.3166 | 57.07 | -0.22% | 0.05x | WEAK 29/100 | EXTREME 87/100 | Do nothing |
| 8 | AKE/USD | 0.00039661 | 54.40 | -0.60% | 0.40x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 9 | PENGU/USD | 0.003273 | 48.82 | +0.52% | 0.43x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 10 | ALGO/USD | 0.10809 | 42.83 | -0.68% | 0.58x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | KMNO/USD | 0.01852 | 42.35 | -2.89% | 0.58x | WEAK 21/100 | EXTREME 98/100 | Do nothing |
| 12 | DGAI/USD | 0.72043 | 41.78 | -0.14% | 1.01x | WEAK 31/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09603 | 100.00 | +0.72% | 9.67x | 11876 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
