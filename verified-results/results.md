# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T14:25:10.269779+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49818082746
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9d312c26a6270aeb5bc285222516f07b2827632f (atomic ledger/results publication)
**Ledger generation:** 4390 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8014 | 80.644 | 68.375 | +5.73% | -0.55% | 5.57x | 13.7 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | TAO/USD | 147.6824 | 78.577 | 68.297 | +2.27% | -0.94% | 2.69x | 5.1 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 23.694 | 73.925 | 68.072 | +2.94% | -0.23% | 1.70x | 9.3 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.551e-06 | 71.322 | 60.095 | +2.72% | -0.75% | 3.78x | 5.6 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.023978 | 71.073 | 64.650 | +5.74% | +0.71% | 1.29x | 12.5 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | LTC/USD | 40.99 | 70.562 | 60.328 | +0.94% | -0.17% | 2.11x | 2.4 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BASED/USD | 0.0519 | 62.211 | 63.440 | +5.00% | -0.17% | 0.96x | 15.4 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.0992 | 48.582 | 54.397 | +2.90% | -0.90% | 0.87x | 20.2 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.28026 | 44.407 | 43.597 | +0.54% | -0.25% | 1.20x | 0.2 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07406 | 38.131 | 46.014 | +1.62% | -0.64% | 0.53x | 8.1 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | POL/USD | 0.0573 | 33.085 | 36.468 | +1.13% | -0.87% | 1.09x | 8.7 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.528 | 29.253 | 42.612 | +0.69% | -1.16% | 0.25x | 5.4 | 2026-12-16T14:25:03.862476+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 68.375 | 0.8014 | -0.55% | 5.57x |
| 2 | TAO/USD | 68.297 | 147.6824 | -0.94% | 2.69x |
| 3 | VVV/USD | 68.072 | 23.694 | -0.23% | 1.70x |
| 4 | SENT/USD | 64.650 | 0.023978 | +0.71% | 1.29x |
| 5 | BASED/USD | 63.440 | 0.0519 | -0.17% | 0.96x |
| 6 | LTC/USD | 60.328 | 40.99 | -0.17% | 2.11x |
| 7 | PEPE/USD | 60.095 | 3.551e-06 | -0.75% | 3.78x |
| 8 | ENA/USD | 54.397 | 0.0992 | -0.90% | 0.87x |
| 9 | CC/USD | 46.014 | 0.07406 | -0.64% | 0.53x |
| 10 | TRX/USD | 43.597 | 0.28026 | -0.25% | 1.20x |
| 11 | AVAX/USD | 42.612 | 5.528 | -1.16% | 0.25x |
| 12 | POL/USD | 36.468 | 0.0573 | -0.87% | 1.09x |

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

- Persisted scans: 4390; predictions: 42574; observations: 2654043.
- Matured sampled outcomes across 1/6/24/48h: 125141; gap abstentions: 39908. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49818082746 · **Generation:** 4390 · **Legacy run:** 49818082746
**Main quote time:** 2026-12-16T14:25:10.269779+00:00 · **Legacy report time:** 2026-12-16T14:25:48.062098+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8014 | 80.64 | -0.55% | 5.57x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 2 | TAO/USD | 147.6824 | 78.58 | -0.94% | 2.69x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 23.694 | 73.92 | -0.23% | 1.70x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.551e-06 | 71.32 | -0.75% | 3.78x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD ⭐ | 0.023978 | 71.07 | +0.71% | 1.29x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 6 | LTC/USD | 40.99 | 70.56 | -0.17% | 2.11x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | BASED/USD | 0.0519 | 62.21 | -0.17% | 0.96x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | ENA/USD | 0.0992 | 48.58 | -0.90% | 0.87x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | TRX/USD | 0.28026 | 44.41 | -0.25% | 1.20x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | CC/USD | 0.07406 | 38.13 | -0.64% | 0.53x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | POL/USD | 0.0573 | 33.08 | -0.87% | 1.09x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | AVAX/USD | 5.528 | 29.25 | -1.16% | 0.25x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.023978 | 66.73 | +0.71% | 1.29x | 1800 | STRONG 73/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
