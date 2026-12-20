# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T16:09:31.147487+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50647244522
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 533e62a822412d9b128220ca5a120b97ac17b317 (atomic ledger/results publication)
**Ledger generation:** 4796 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.843 | 95.606 | 93.872 | +11.44% | -0.05% | 1.20x | 12.3 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04084 | 66.848 | 67.171 | +4.69% | +0.75% | 0.59x | 14.7 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6566 | 64.619 | 73.585 | +9.36% | -0.59% | 0.40x | 7.6 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8789 | 63.717 | 71.186 | +7.88% | -0.23% | 0.37x | 15.0 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.1083 | 60.775 | 64.502 | +3.66% | -0.56% | 0.91x | 9.2 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1619 | 59.258 | 62.852 | +5.27% | +0.19% | 0.55x | 12.4 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.501 | 42.494 | 44.586 | +2.63% | -0.04% | 0.81x | 20.0 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | WEAK 16/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.7381 | 36.732 | 35.944 | +1.31% | +0.44% | 0.86x | 9.9 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 9 | VET/USD | 0.004714 | 30.214 | 36.539 | +3.33% | +0.11% | 0.31x | 38.2 | 2026-12-20T16:09:23.653070+00:00 | Not calibrated | WEAK 20/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.872 | 31.843 | -0.05% | 1.20x |
| 2 | PROS/USD | 73.585 | 0.6566 | -0.59% | 0.40x |
| 3 | PIEVERSE/USD | 71.186 | 3.8789 | -0.23% | 0.37x |
| 4 | NIGHT/USD | 67.171 | 0.04084 | +0.75% | 0.59x |
| 5 | ALGO/USD | 64.502 | 0.1083 | -0.56% | 0.91x |
| 6 | PONS/USD | 62.852 | 0.1619 | +0.19% | 0.55x |
| 7 | PEARL/USD | 44.586 | 1.501 | -0.04% | 0.81x |
| 8 | VET/USD | 36.539 | 0.004714 | +0.11% | 0.31x |
| 9 | MORPHO/USD | 35.944 | 1.7381 | +0.44% | 0.86x |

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

- Persisted scans: 4796; predictions: 47171; observations: 2897934.
- Matured sampled outcomes across 1/6/24/48h: 139328; gap abstentions: 45846. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50647244522 · **Generation:** 4796 · **Legacy run:** 50647244522
**Main quote time:** 2026-12-20T16:09:31.147487+00:00 · **Legacy report time:** 2026-12-20T16:10:14.533125+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.843 | 95.61 | -0.05% | 1.20x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 2 | NIGHT/USD | 0.04084 | 66.85 | +0.75% | 0.59x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 3 | PROS/USD | 0.6566 | 64.62 | -0.59% | 0.40x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 4 | PIEVERSE/USD | 3.8789 | 63.72 | -0.23% | 0.37x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 5 | ALGO/USD | 0.1083 | 60.77 | -0.56% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | PONS/USD | 0.1619 | 59.26 | +0.19% | 0.55x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 7 | PEARL/USD | 1.501 | 42.49 | -0.04% | 0.81x | WEAK 16/100 | EXTREME 85/100 | Do nothing |
| 8 | MORPHO/USD | 1.7381 | 36.73 | +0.44% | 0.86x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 9 | VET/USD | 0.004714 | 30.21 | +0.11% | 0.31x | WEAK 20/100 | EXTREME 87/100 | Do nothing |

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
