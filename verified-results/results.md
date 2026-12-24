# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T15:25:49.999916+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51613368512
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 73c366e7cdc7f9e6dc99137f17ea8b7687b1c83f (atomic ledger/results publication)
**Ledger generation:** 5286 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.82005 | 112.437 | 96.267 | +5.91% | +0.23% | 8.41x | 0.2 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 773.4 | 108.427 | 96.959 | +8.66% | -0.71% | 4.36x | 6.1 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 49467.7 | 106.083 | 91.671 | +5.24% | -0.12% | 2.68x | 0.0 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1323 | 99.334 | 86.221 | +5.00% | -0.38% | 7.79x | 7.6 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1584.86 | 94.794 | 81.524 | +3.96% | -0.35% | 3.89x | 2.3 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003083 | 93.755 | 87.208 | +10.42% | -0.23% | 1.77x | 9.7 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.133303 | 91.493 | 76.561 | +4.60% | -0.01% | 3.90x | 4.8 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 8 | VVV/USD | 33.595 | 90.339 | 78.288 | +3.69% | -0.59% | 3.41x | 5.1 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5902 | 87.938 | 71.748 | +2.98% | +0.24% | 5.46x | 3.4 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SOL/USD | 61.77 | 85.564 | 84.263 | +4.41% | +0.10% | 1.08x | 3.2 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 11 | INJ/USD | 5.312 | 83.362 | 77.091 | +6.33% | -0.49% | 1.87x | 5.6 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 12 | STRK/USD | 0.06164 | 80.608 | 79.658 | +11.99% | +1.34% | 0.42x | 14.6 | 2026-12-24T15:25:43.754040+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.959 | 773.4 | -0.71% | 4.36x |
| 2 | XRP/USD | 96.267 | 0.82005 | +0.23% | 8.41x |
| 3 | XBT/USD | 91.671 | 49467.7 | -0.12% | 2.68x |
| 4 | PUMP/USD | 87.208 | 0.003083 | -0.23% | 1.77x |
| 5 | ENA/USD | 86.221 | 0.1323 | -0.38% | 7.79x |
| 6 | SOL/USD | 84.263 | 61.77 | +0.10% | 1.08x |
| 7 | ETH/USD | 81.524 | 1584.86 | -0.35% | 3.89x |
| 8 | STRK/USD | 79.658 | 0.06164 | +1.34% | 0.42x |
| 9 | VVV/USD | 78.288 | 33.595 | -0.59% | 3.41x |
| 10 | INJ/USD | 77.091 | 5.312 | -0.49% | 1.87x |
| 11 | ADA/USD | 76.561 | 0.133303 | -0.01% | 3.90x |
| 12 | SUI/USD | 71.748 | 0.5902 | +0.24% | 5.46x |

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

- Persisted scans: 5286; predictions: 51174; observations: 3192271.
- Matured sampled outcomes across 1/6/24/48h: 151396; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51613368512 · **Generation:** 5286 · **Legacy run:** 51613368512
**Main quote time:** 2026-12-24T15:25:49.999916+00:00 · **Legacy report time:** 2026-12-24T15:26:16.188768+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.82005 | 112.44 | +0.23% | 8.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 773.4 | 108.43 | -0.71% | 4.36x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 49467.7 | 106.08 | -0.12% | 2.68x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.1323 | 99.33 | -0.38% | 7.79x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1584.86 | 94.79 | -0.35% | 3.89x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | PUMP/USD | 0.003083 | 93.75 | -0.23% | 1.77x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.133303 | 91.49 | -0.01% | 3.90x | STRONG 76/100 | HIGH 61/100 | Watch |
| 8 | VVV/USD | 33.595 | 90.34 | -0.59% | 3.41x | STRONG 75/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD ⭐ | 0.5902 | 87.94 | +0.24% | 5.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | SOL/USD ⭐ | 61.77 | 85.56 | +0.10% | 1.08x | STRONG 78/100 | HIGH 62/100 | Watch |
| 11 | INJ/USD | 5.312 | 83.36 | -0.49% | 1.87x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 12 | STRK/USD | 0.06164 | 80.61 | +1.34% | 0.42x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.82097 | 99.68 | +0.23% | 8.41x | 33408 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 61.77 | 97.38 | +0.10% | 1.08x | 31715 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5905 | 92.31 | +0.24% | 5.46x | 5780 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD | 8.05267 | 89.80 | +0.24% | 9.58x | 4922 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | AAVE/USD | 96.12 | 88.44 | +0.15% | 6.90x | 3461 | STRONG 89/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XRP/USD, SUI/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
