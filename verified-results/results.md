# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T18:46:53.267438+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52153857382
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 62101b4c5e6f2488b0af11d5b7e150013bdf01c5 (atomic ledger/results publication)
**Ledger generation:** 5597 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1605.63 | 80.303 | 67.171 | +1.74% | +0.01% | 2.31x | 0.1 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003476 | 71.916 | 77.876 | +11.09% | -0.03% | 0.42x | 8.6 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04003 | 71.234 | 71.117 | +4.41% | -0.10% | 1.06x | 5.0 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 823.57 | 69.396 | 70.235 | +2.48% | -0.09% | 0.96x | 4.3 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 399.94 | 67.371 | 71.362 | +2.78% | +0.10% | 0.55x | 6.2 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 50134.5 | 60.702 | 66.866 | +1.70% | -0.03% | 0.40x | 0.0 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.72233 | 60.537 | 60.147 | +4.82% | +0.12% | 0.98x | 33.8 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SOL/USD | 61.01 | 59.451 | 66.094 | +1.82% | +0.02% | 0.33x | 3.3 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 42.42 | 52.035 | 48.525 | +0.57% | -0.19% | 1.45x | 2.4 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TAO/USD | 186.5287 | 50.864 | 54.079 | +0.44% | -0.27% | 0.82x | 8.1 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 69.91 | 42.755 | 51.422 | +0.60% | -0.04% | 0.15x | 2.9 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.049037 | 41.327 | 40.279 | +0.35% | +0.16% | 1.03x | 1.0 | 2026-12-27T18:46:44.871219+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 77.876 | 0.003476 | -0.03% | 0.42x |
| 2 | XMR/USD | 71.362 | 399.94 | +0.10% | 0.55x |
| 3 | NIGHT/USD | 71.117 | 0.04003 | -0.10% | 1.06x |
| 4 | ZEC/USD | 70.235 | 823.57 | -0.09% | 0.96x |
| 5 | ETH/USD | 67.171 | 1605.63 | +0.01% | 2.31x |
| 6 | XBT/USD | 66.866 | 50134.5 | -0.03% | 0.40x |
| 7 | SOL/USD | 66.094 | 61.01 | +0.02% | 0.33x |
| 8 | DGAI/USD | 60.147 | 0.72233 | +0.12% | 0.98x |
| 9 | TAO/USD | 54.079 | 186.5287 | -0.27% | 0.82x |
| 10 | HYPE/USD | 51.422 | 69.91 | -0.04% | 0.15x |
| 11 | LTC/USD | 48.525 | 42.42 | -0.19% | 1.45x |
| 12 | XDG/USD | 40.279 | 0.049037 | +0.16% | 1.03x |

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

- Persisted scans: 5597; predictions: 54036; observations: 3379883.
- Matured sampled outcomes across 1/6/24/48h: 163923; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52153857382 · **Generation:** 5597 · **Legacy run:** 52153857382
**Main quote time:** 2026-12-27T18:46:53.267438+00:00 · **Legacy report time:** 2026-12-27T18:47:17.015284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1605.63 | 80.30 | +0.01% | 2.31x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.003476 | 71.92 | -0.03% | 0.42x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD | 0.04003 | 71.23 | -0.10% | 1.06x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 823.57 | 69.40 | -0.09% | 0.96x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 399.94 | 67.37 | +0.10% | 0.55x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 50134.5 | 60.70 | -0.03% | 0.40x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | DGAI/USD | 0.72233 | 60.54 | +0.12% | 0.98x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | SOL/USD | 61.01 | 59.45 | +0.02% | 0.33x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 42.42 | 52.04 | -0.19% | 1.45x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 10 | TAO/USD | 186.5287 | 50.86 | -0.27% | 0.82x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | HYPE/USD | 69.91 | 42.76 | -0.04% | 0.15x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.049037 | 41.33 | +0.16% | 1.03x | MODERATE 46/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09206 | 65.79 | +1.01% | 9.35x | 4492 | STRONG 88/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
