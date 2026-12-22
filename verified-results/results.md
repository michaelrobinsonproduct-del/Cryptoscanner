# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T07:22:17.436388+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50998965988
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a81cea5e87a7a172d7ce193f65af58ee41435487 (atomic ledger/results publication)
**Ledger generation:** 4986 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15414 | 83.212 | 79.782 | +4.37% | +1.55% | 0.57x | 11.7 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.73136 | 61.511 | 62.191 | +3.82% | -0.44% | 1.15x | 16.3 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.3437 | 56.951 | 59.138 | +6.81% | +0.53% | 0.52x | 35.0 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 43/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | VVV/USD | 29.314 | 52.059 | 57.209 | +0.71% | -0.69% | 0.83x | 3.8 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | FET/USD | 0.0816 | 47.073 | 46.115 | +3.29% | +0.49% | 0.85x | 24.4 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | CAP/USD | 0.097411 | 42.880 | 45.422 | +1.99% | +0.45% | 0.52x | 0.5 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4448 | 42.577 | 39.075 | +1.81% | +0.85% | 0.93x | 18.0 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PROS/USD | 0.6898 | 41.460 | 38.946 | +3.59% | +1.78% | 0.36x | 35.0 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | WLD/USD | 0.2409 | 37.400 | 37.013 | +0.75% | +0.92% | 0.58x | 8.3 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | CC/USD | 0.08169 | 34.130 | 44.584 | +1.78% | -0.57% | 0.24x | 8.6 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | DCR/USD | 7.423 | 33.084 | 38.169 | +1.68% | -0.13% | 0.56x | 10.8 | 2026-12-22T07:22:11.810660+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 79.782 | 0.15414 | +1.55% | 0.57x |
| 2 | DGAI/USD | 62.191 | 0.73136 | -0.44% | 1.15x |
| 3 | ENSO/USD | 59.138 | 0.3437 | +0.53% | 0.52x |
| 4 | VVV/USD | 57.209 | 29.314 | -0.69% | 0.83x |
| 5 | FET/USD | 46.115 | 0.0816 | +0.49% | 0.85x |
| 6 | CAP/USD | 45.422 | 0.097411 | +0.45% | 0.52x |
| 7 | CC/USD | 44.584 | 0.08169 | -0.57% | 0.24x |
| 8 | PEARL/USD | 39.075 | 1.4448 | +0.85% | 0.93x |
| 9 | PROS/USD | 38.946 | 0.6898 | +1.78% | 0.36x |
| 10 | DCR/USD | 38.169 | 7.423 | -0.13% | 0.56x |
| 11 | WLD/USD | 37.013 | 0.2409 | +0.92% | 0.58x |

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

- Persisted scans: 4986; predictions: 48521; observations: 3012657.
- Matured sampled outcomes across 1/6/24/48h: 142282; gap abstentions: 48674. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 996 (sampled only; not a success-rate estimate).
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

**Writer:** 50998965988 · **Generation:** 4986 · **Legacy run:** 50998965988
**Main quote time:** 2026-12-22T07:22:17.436388+00:00 · **Legacy report time:** 2026-12-22T07:22:52.083574+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15414 | 83.21 | +1.55% | 0.57x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 2 | DGAI/USD | 0.73136 | 61.51 | -0.44% | 1.15x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 3 | ENSO/USD | 0.3437 | 56.95 | +0.53% | 0.52x | WEAK 43/100 | EXTREME 94/100 | Do nothing |
| 4 | VVV/USD | 29.314 | 52.06 | -0.69% | 0.83x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 5 | FET/USD | 0.0816 | 47.07 | +0.49% | 0.85x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 6 | CAP/USD | 0.097411 | 42.88 | +0.45% | 0.52x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 7 | PEARL/USD | 1.4448 | 42.58 | +0.85% | 0.93x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 8 | PROS/USD | 0.6898 | 41.46 | +1.78% | 0.36x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 9 | WLD/USD | 0.2409 | 37.40 | +0.92% | 0.58x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 10 | CC/USD | 0.08169 | 34.13 | -0.57% | 0.24x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | DCR/USD | 7.423 | 33.08 | -0.13% | 0.56x | WEAK 17/100 | EXTREME 87/100 | Do nothing |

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
