# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T10:28:25.002532+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52500481368
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 51493d228010aaa2b5e0e20f42c0224151fcaca1 (atomic ledger/results publication)
**Ledger generation:** 5789 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.492 | 93.264 | 84.567 | +4.84% | +0.05% | 1.84x | 8.6 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09592 | 87.537 | 89.201 | +8.38% | +0.19% | 0.74x | 2.1 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2272 | 75.765 | 60.316 | +0.95% | +0.09% | 10.48x | 2.7 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003508 | 66.580 | 48.556 | +0.40% | +0.60% | 3.05x | 8.6 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3158 | 65.607 | 72.417 | +7.31% | -0.22% | 0.43x | 9.5 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | KMNO/USD | 0.01864 | 63.479 | 65.873 | +6.09% | -0.96% | 1.24x | 16.1 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00039945 | 59.011 | 64.900 | +7.44% | -0.02% | 0.42x | 24.3 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ZEREBRO/USD | 0.02231 | 55.380 | 53.354 | +6.80% | -0.62% | 1.51x | 44.9 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | WEAK 33/100 | EXTREME 95/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.10901 | 53.602 | 54.727 | +2.25% | +0.34% | 0.72x | 11.9 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003264 | 51.279 | 48.470 | +2.93% | +0.34% | 1.11x | 9.2 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.02992 | 44.028 | 51.539 | +3.39% | +0.40% | 0.05x | 6.7 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286083 | 38.634 | 41.350 | +0.63% | -0.06% | 0.76x | 1.2 | 2026-12-29T10:28:17.289682+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.201 | 0.09592 | +0.19% | 0.74x |
| 2 | VVV/USD | 84.567 | 38.492 | +0.05% | 1.84x |
| 3 | GRASS/USD | 72.417 | 0.3158 | -0.22% | 0.43x |
| 4 | KMNO/USD | 65.873 | 0.01864 | -0.96% | 1.24x |
| 5 | AKE/USD | 64.900 | 0.00039945 | -0.02% | 0.42x |
| 6 | NEAR/USD | 60.316 | 2.2272 | +0.09% | 10.48x |
| 7 | ALGO/USD | 54.727 | 0.10901 | +0.34% | 0.72x |
| 8 | ZEREBRO/USD | 53.354 | 0.02231 | -0.62% | 1.51x |
| 9 | ZAMA/USD | 51.539 | 0.02992 | +0.40% | 0.05x |
| 10 | PUMP/USD | 48.556 | 0.003508 | +0.60% | 3.05x |
| 11 | PENGU/USD | 48.470 | 0.003264 | +0.34% | 1.11x |
| 12 | TRX/USD | 41.350 | 0.286083 | -0.06% | 0.76x |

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

- Persisted scans: 5789; predictions: 55560; observations: 3495965.
- Matured sampled outcomes across 1/6/24/48h: 169128; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52500481368 · **Generation:** 5789 · **Legacy run:** 52500481368
**Main quote time:** 2026-12-29T10:28:25.002532+00:00 · **Legacy report time:** 2026-12-29T10:29:02.653463+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.492 | 93.26 | +0.05% | 1.84x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09592 | 87.54 | +0.19% | 0.74x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2272 | 75.76 | +0.09% | 10.48x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD | 0.003508 | 66.58 | +0.60% | 3.05x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | GRASS/USD | 0.3158 | 65.61 | -0.22% | 0.43x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 6 | KMNO/USD | 0.01864 | 63.48 | -0.96% | 1.24x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 7 | AKE/USD | 0.00039945 | 59.01 | -0.02% | 0.42x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 8 | ZEREBRO/USD | 0.02231 | 55.38 | -0.62% | 1.51x | WEAK 33/100 | EXTREME 95/100 | Do nothing |
| 9 | ALGO/USD | 0.10901 | 53.60 | +0.34% | 0.72x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 10 | PENGU/USD ⭐ | 0.003264 | 51.28 | +0.34% | 1.11x | STRONG 71/100 | HIGH 67/100 | Watch |
| 11 | ZAMA/USD | 0.02992 | 44.03 | +0.40% | 0.05x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 12 | TRX/USD | 0.286083 | 38.63 | -0.06% | 0.76x | WEAK 24/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.492 | 88.53 | +0.05% | 1.84x | 16153 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.2272 | 63.62 | +0.09% | 10.48x | 12278 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003281 | 62.23 | +0.34% | 1.11x | 2113 | STRONG 76/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
