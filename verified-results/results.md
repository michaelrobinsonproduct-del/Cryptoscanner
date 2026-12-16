# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T15:00:43.219429+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49825541718
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4db777877d16beedeb1c8ed6a55654a443377f48 (atomic ledger/results publication)
**Ledger generation:** 4393 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.55e-06 | 71.799 | 60.784 | +2.69% | +0.31% | 1.95x | 5.6 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.0991 | 68.383 | 53.886 | +2.80% | -0.10% | 3.73x | 20.2 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | VVV/USD | 23.836 | 66.312 | 69.838 | +3.55% | +0.08% | 0.61x | 15.1 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TAO/USD | 147.8907 | 63.822 | 66.000 | +2.41% | +0.11% | 0.73x | 11.7 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.806 | 61.402 | 70.162 | +6.33% | -0.09% | 0.17x | 18.7 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.024054 | 58.984 | 67.061 | +6.07% | -0.75% | 0.56x | 12.5 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | BASED/USD | 0.05158 | 55.938 | 54.990 | +4.35% | -1.42% | 1.80x | 23.3 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | XMR/USD | 353.87 | 55.848 | 51.659 | +1.31% | +0.04% | 1.40x | 25.0 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 9 | POL/USD | 0.05714 | 53.494 | 38.145 | +0.85% | +0.07% | 3.17x | 1.8 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 10 | TRX/USD | 0.279628 | 39.879 | 40.602 | +0.32% | -0.08% | 0.97x | 3.2 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1382 | 30.783 | 28.718 | +0.66% | -0.36% | 1.39x | 14.5 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | MORPHO/USD | 1.3171 | 29.564 | 34.828 | +0.95% | -0.02% | 0.48x | 5.9 | 2026-12-16T15:00:36.412882+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 70.162 | 0.806 | -0.09% | 0.17x |
| 2 | VVV/USD | 69.838 | 23.836 | +0.08% | 0.61x |
| 3 | SENT/USD | 67.061 | 0.024054 | -0.75% | 0.56x |
| 4 | TAO/USD | 66.000 | 147.8907 | +0.11% | 0.73x |
| 5 | PEPE/USD | 60.784 | 3.55e-06 | +0.31% | 1.95x |
| 6 | BASED/USD | 54.990 | 0.05158 | -1.42% | 1.80x |
| 7 | ENA/USD | 53.886 | 0.0991 | -0.10% | 3.73x |
| 8 | XMR/USD | 51.659 | 353.87 | +0.04% | 1.40x |
| 9 | TRX/USD | 40.602 | 0.279628 | -0.08% | 0.97x |
| 10 | POL/USD | 38.145 | 0.05714 | +0.07% | 3.17x |
| 11 | MORPHO/USD | 34.828 | 1.3171 | -0.02% | 0.48x |
| 12 | PONS/USD | 28.718 | 0.1382 | -0.36% | 1.39x |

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

- Persisted scans: 4393; predictions: 42609; observations: 2655846.
- Matured sampled outcomes across 1/6/24/48h: 125261; gap abstentions: 39956. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49825541718 · **Generation:** 4393 · **Legacy run:** 49825541718
**Main quote time:** 2026-12-16T15:00:43.219429+00:00 · **Legacy report time:** 2026-12-16T15:01:15.925371+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.55e-06 | 71.80 | +0.31% | 1.95x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.0991 | 68.38 | -0.10% | 3.73x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 3 | VVV/USD | 23.836 | 66.31 | +0.08% | 0.61x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | TAO/USD | 147.8907 | 63.82 | +0.11% | 0.73x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 5 | TRUMP/USD | 0.806 | 61.40 | -0.09% | 0.17x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 6 | SENT/USD | 0.024054 | 58.98 | -0.75% | 0.56x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 7 | BASED/USD | 0.05158 | 55.94 | -1.42% | 1.80x | WEAK 38/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | XMR/USD | 353.87 | 55.85 | +0.04% | 1.40x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 9 | POL/USD | 0.05714 | 53.49 | +0.07% | 3.17x | STRONG 72/100 | HIGH 60/100 | Watch |
| 10 | TRX/USD | 0.279628 | 39.88 | -0.08% | 0.97x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 11 | PONS/USD | 0.1382 | 30.78 | -0.36% | 1.39x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | MORPHO/USD | 1.3171 | 29.56 | -0.02% | 0.48x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 4.5595 | 77.90 | +3.42% | 1.40x | 3122 | MODERATE 69/100 | EXTREME 92/100 | Do nothing |
| 2 | PEPE/USD ⭐ | 3.55e-06 | 71.58 | +0.31% | 1.95x | 4458 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
