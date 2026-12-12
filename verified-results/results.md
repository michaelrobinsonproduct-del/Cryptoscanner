# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T04:25:20.030861+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48930084794
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 394fe1765db2842057fb15a4b3564bfa616ba540 (atomic ledger/results publication)
**Ledger generation:** 3865 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1029 | 88.263 | 85.801 | +6.85% | -2.00% | 2.25x | 9.7 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | VVV/USD | 22.283 | 78.905 | 60.993 | +1.90% | +0.58% | 2.83x | 4.5 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1457.68 | 72.418 | 59.256 | +0.61% | -0.13% | 2.38x | 0.1 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 47467.1 | 65.942 | 62.960 | +1.14% | -0.14% | 1.37x | 0.0 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PONS/USD | 0.133 | 61.620 | 72.645 | +11.30% | -0.82% | 0.31x | 7.5 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.07062 | 57.692 | 59.316 | +5.21% | -1.19% | 1.43x | 17.0 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 7 | ZEC/USD | 732.18 | 57.140 | 66.059 | +2.13% | -0.07% | 0.14x | 7.6 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.77847 | 56.024 | 58.897 | +0.57% | -0.18% | 0.80x | 0.1 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SOL/USD | 57.82 | 55.701 | 60.611 | +0.93% | -0.05% | 0.53x | 1.7 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5825 | 51.138 | 60.569 | +0.92% | -0.43% | 0.27x | 1.7 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0476345 | 49.396 | 53.486 | +0.75% | -0.24% | 0.71x | 0.1 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.5819 | 49.192 | 57.402 | +0.62% | -0.40% | 0.38x | 3.9 | 2026-12-12T04:25:14.054399+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 85.801 | 0.1029 | -2.00% | 2.25x |
| 2 | PONS/USD | 72.645 | 0.133 | -0.82% | 0.31x |
| 3 | ZEC/USD | 66.059 | 732.18 | -0.07% | 0.14x |
| 4 | XBT/USD | 62.960 | 47467.1 | -0.14% | 1.37x |
| 5 | VVV/USD | 60.993 | 22.283 | +0.58% | 2.83x |
| 6 | SOL/USD | 60.611 | 57.82 | -0.05% | 0.53x |
| 7 | SUI/USD | 60.569 | 0.5825 | -0.43% | 0.27x |
| 8 | SYRUP/USD | 59.316 | 0.07062 | -1.19% | 1.43x |
| 9 | ETH/USD | 59.256 | 1457.68 | -0.13% | 2.38x |
| 10 | XRP/USD | 58.897 | 0.77847 | -0.18% | 0.80x |
| 11 | NEAR/USD | 57.402 | 2.5819 | -0.40% | 0.38x |
| 12 | XDG/USD | 53.486 | 0.0476345 | -0.24% | 0.71x |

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

- Persisted scans: 3865; predictions: 36617; observations: 2339150.
- Matured sampled outcomes across 1/6/24/48h: 105595; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 771 (sampled only; not a success-rate estimate).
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

**Writer:** 48930084794 · **Generation:** 3865 · **Legacy run:** 48930084794
**Main quote time:** 2026-12-12T04:25:20.030861+00:00 · **Legacy report time:** 2026-12-12T04:26:01.005008+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1029 | 88.26 | -2.00% | 2.25x | STRONG 74/100 | HIGH 65/100 | Do nothing |
| 2 | VVV/USD ⭐ | 22.283 | 78.90 | +0.58% | 2.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1457.68 | 72.42 | -0.13% | 2.38x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 47467.1 | 65.94 | -0.14% | 1.37x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | PONS/USD | 0.133 | 61.62 | -0.82% | 0.31x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 6 | SYRUP/USD | 0.07062 | 57.69 | -1.19% | 1.43x | WEAK 44/100 | VERY_HIGH 83/100 | Watch |
| 7 | ZEC/USD | 732.18 | 57.14 | -0.07% | 0.14x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XRP/USD | 0.77847 | 56.02 | -0.18% | 0.80x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | SOL/USD | 57.82 | 55.70 | -0.05% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.5825 | 51.14 | -0.43% | 0.27x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0476345 | 49.40 | -0.24% | 0.71x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NEAR/USD | 2.5819 | 49.19 | -0.40% | 0.38x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.336 | 68.79 | +0.58% | 2.83x | 8818 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.647e-06 | 57.19 | +0.14% | 2.12x | 3281 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
