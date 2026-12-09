# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T12:24:20.945351+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48300400932
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f0d320e75a55d1f7ce0657266e57418f3157698 (atomic ledger/results publication)
**Ledger generation:** 3543 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.61 | 78.753 | 80.400 | +3.86% | +0.59% | 0.54x | 3.2 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.3239 | 78.459 | 75.169 | +7.47% | -0.22% | 1.44x | 9.3 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.07754 | 77.133 | 73.131 | +10.22% | +0.86% | 0.97x | 40.0 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 4 | XBT/USD | 48686.2 | 76.938 | 75.599 | +2.94% | +0.26% | 1.00x | 0.0 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LINK/USD | 7.32867 | 75.221 | 58.630 | +0.86% | +0.32% | 12.31x | 4.8 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1446.99 | 72.630 | 64.086 | +1.30% | +0.35% | 1.68x | 0.1 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 61.06 | 66.389 | 70.367 | +2.31% | +0.56% | 0.32x | 1.6 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 35.48 | 61.629 | 64.410 | +1.55% | -0.14% | 0.79x | 2.8 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | BLESS/USD | 0.017496 | 61.373 | 57.941 | +10.33% | +1.98% | 0.35x | 42.4 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.79656 | 61.091 | 61.456 | +1.02% | +0.31% | 0.81x | 1.4 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0488101 | 52.072 | 55.116 | +0.59% | +0.37% | 0.51x | 2.2 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.128517 | 50.730 | 55.976 | +0.78% | +0.20% | 0.37x | 3.2 | 2026-12-09T12:24:13.262390+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 80.400 | 61.61 | +0.59% | 0.54x |
| 2 | XBT/USD | 75.599 | 48686.2 | +0.26% | 1.00x |
| 3 | ANTS/USD | 75.169 | 0.3239 | -0.22% | 1.44x |
| 4 | TRUST/USD | 73.131 | 0.07754 | +0.86% | 0.97x |
| 5 | SOL/USD | 70.367 | 61.06 | +0.56% | 0.32x |
| 6 | LTC/USD | 64.410 | 35.48 | -0.14% | 0.79x |
| 7 | ETH/USD | 64.086 | 1446.99 | +0.35% | 1.68x |
| 8 | XRP/USD | 61.456 | 0.79656 | +0.31% | 0.81x |
| 9 | LINK/USD | 58.630 | 7.32867 | +0.32% | 12.31x |
| 10 | BLESS/USD | 57.941 | 0.017496 | +1.98% | 0.35x |
| 11 | ADA/USD | 55.976 | 0.128517 | +0.20% | 0.37x |
| 12 | XDG/USD | 55.116 | 0.0488101 | +0.37% | 0.51x |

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

- Persisted scans: 3543; predictions: 33244; observations: 2147310.
- Matured sampled outcomes across 1/6/24/48h: 93531; gap abstentions: 35977. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48300400932 · **Generation:** 3543 · **Legacy run:** 48300400932
**Main quote time:** 2026-12-09T12:24:20.945351+00:00 · **Legacy report time:** 2026-12-09T12:24:58.728725+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.61 | 78.75 | +0.59% | 0.54x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 2 | ANTS/USD | 0.3239 | 78.46 | -0.22% | 1.44x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 3 | TRUST/USD | 0.07754 | 77.13 | +0.86% | 0.97x | MODERATE 54/100 | VERY_HIGH 84/100 | Watch |
| 4 | XBT/USD ⭐ | 48686.2 | 76.94 | +0.26% | 1.00x | STRONG 83/100 | HIGH 62/100 | Watch |
| 5 | LINK/USD | 7.32867 | 75.22 | +0.32% | 12.31x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1446.99 | 72.63 | +0.35% | 1.68x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD | 61.06 | 66.39 | +0.56% | 0.32x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 35.48 | 61.63 | -0.14% | 0.79x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | BLESS/USD | 0.017496 | 61.37 | +1.98% | 0.35x | MODERATE 46/100 | EXTREME 97/100 | Do nothing |
| 10 | XRP/USD | 0.79656 | 61.09 | +0.31% | 0.81x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0488101 | 52.07 | +0.37% | 0.51x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.128517 | 50.73 | +0.20% | 0.37x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48728.9 | 89.17 | +0.26% | 1.00x | 137972 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1448.03 | 72.13 | +0.35% | 1.68x | 45966 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | DRV/USD | 0.31493 | 62.06 | +0.57% | 1.13x | 2662 | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
