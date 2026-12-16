# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T16:35:14.433475+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49846656288
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3b23b8d28e4aeef227ca0c68f8302b7f9cad4bed (atomic ledger/results publication)
**Ledger generation:** 4400 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7971 | 63.781 | 66.417 | +5.16% | +0.06% | 0.70x | 10.0 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.56e-06 | 63.423 | 63.175 | +2.98% | -0.31% | 1.18x | 5.6 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SENT/USD | 0.023967 | 59.534 | 56.401 | +5.69% | -0.22% | 1.43x | 28.8 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | WEAK 40/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | VVV/USD | 23.526 | 53.371 | 59.099 | +2.21% | -0.33% | 0.59x | 8.5 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ZBCN/USD | 0.001502 | 48.551 | 58.673 | +7.75% | -0.27% | 0.12x | 40.1 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | TAO/USD | 146.1301 | 48.380 | 59.267 | +1.19% | -0.49% | 0.15x | 8.1 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | POL/USD | 0.05689 | 43.593 | 31.386 | +0.41% | -0.56% | 3.92x | 8.8 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 8 | FIL/USD | 0.3764 | 30.013 | 29.092 | +0.35% | -0.89% | 1.54x | 10.6 | 2026-12-16T16:35:08.895146+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 66.417 | 0.7971 | +0.06% | 0.70x |
| 2 | PEPE/USD | 63.175 | 3.56e-06 | -0.31% | 1.18x |
| 3 | TAO/USD | 59.267 | 146.1301 | -0.49% | 0.15x |
| 4 | VVV/USD | 59.099 | 23.526 | -0.33% | 0.59x |
| 5 | ZBCN/USD | 58.673 | 0.001502 | -0.27% | 0.12x |
| 6 | SENT/USD | 56.401 | 0.023967 | -0.22% | 1.43x |
| 7 | POL/USD | 31.386 | 0.05689 | -0.56% | 3.92x |
| 8 | FIL/USD | 29.092 | 0.3764 | -0.89% | 1.54x |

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

- Persisted scans: 4400; predictions: 42689; observations: 2660053.
- Matured sampled outcomes across 1/6/24/48h: 125584; gap abstentions: 40063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49846656288 · **Generation:** 4400 · **Legacy run:** 49846656288
**Main quote time:** 2026-12-16T16:35:14.433475+00:00 · **Legacy report time:** 2026-12-16T16:35:53.046569+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.7971 | 63.78 | +0.06% | 0.70x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 2 | PEPE/USD | 3.56e-06 | 63.42 | -0.31% | 1.18x | WEAK 42/100 | HIGH 68/100 | Watch |
| 3 | SENT/USD | 0.023967 | 59.53 | -0.22% | 1.43x | WEAK 40/100 | EXTREME 85/100 | Do nothing |
| 4 | VVV/USD | 23.526 | 53.37 | -0.33% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ZBCN/USD | 0.001502 | 48.55 | -0.27% | 0.12x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 6 | TAO/USD | 146.1301 | 48.38 | -0.49% | 0.15x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | POL/USD | 0.05689 | 43.59 | -0.56% | 3.92x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 8 | FIL/USD | 0.3764 | 30.01 | -0.89% | 1.54x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |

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
