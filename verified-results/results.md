# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T05:04:33.133001+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48232581267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c9ee5686c2db3efb8f3594343ef45a0580e6ebbd (atomic ledger/results publication)
**Ledger generation:** 3500 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.713e-06 | 63.606 | 47.389 | +0.38% | +0.24% | 5.20x | 2.7 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 47471.5 | 56.774 | 57.620 | +0.38% | +0.11% | 0.86x | 0.0 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 3 | AZTEC/USD | 0.008721 | 53.132 | 37.846 | +1.98% | +0.06% | 2.69x | 13.8 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XLM/USD | 0.121985 | 43.033 | 49.215 | +0.59% | -0.16% | 0.46x | 1.2 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TRUST/USD | 0.07186 | 42.576 | 40.688 | +2.15% | +1.99% | 0.19x | 34.9 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | XAUT/USD | 3757 | 31.863 | 36.581 | +0.70% | -0.04% | 0.55x | 0.3 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | PAXG/USD | 3752.25 | 31.822 | 40.494 | +0.62% | -0.05% | 0.16x | 1.5 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.084151 | 26.260 | 34.379 | +0.92% | -0.29% | 0.33x | 6.1 | 2026-12-09T05:04:26.900090+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 57.620 | 47471.5 | +0.11% | 0.86x |
| 2 | XLM/USD | 49.215 | 0.121985 | -0.16% | 0.46x |
| 3 | PEPE/USD | 47.389 | 3.713e-06 | +0.24% | 5.20x |
| 4 | TRUST/USD | 40.688 | 0.07186 | +1.99% | 0.19x |
| 5 | PAXG/USD | 40.494 | 3752.25 | -0.05% | 0.16x |
| 6 | AZTEC/USD | 37.846 | 0.008721 | +0.06% | 2.69x |
| 7 | XAUT/USD | 36.581 | 3757 | -0.04% | 0.55x |
| 8 | CAP/USD | 34.379 | 0.084151 | -0.29% | 0.33x |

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

- Persisted scans: 3500; predictions: 32799; observations: 2121687.
- Matured sampled outcomes across 1/6/24/48h: 92733; gap abstentions: 35461. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48232581267 · **Generation:** 3500 · **Legacy run:** 48232581267
**Main quote time:** 2026-12-09T05:04:33.133001+00:00 · **Legacy report time:** 2026-12-09T05:05:05.414076+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.713e-06 | 63.61 | +0.24% | 5.20x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 47471.5 | 56.77 | +0.11% | 0.86x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 3 | AZTEC/USD | 0.008721 | 53.13 | +0.06% | 2.69x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | XLM/USD | 0.121985 | 43.03 | -0.16% | 0.46x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TRUST/USD | 0.07186 | 42.58 | +1.99% | 0.19x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 6 | XAUT/USD | 3757 | 31.86 | -0.04% | 0.55x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | PAXG/USD | 3752.25 | 31.82 | -0.05% | 0.16x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CAP/USD | 0.084151 | 26.26 | -0.29% | 0.33x | WEAK 18/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04381 | 81.38 | +1.46% | 2.27x | 8571 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
