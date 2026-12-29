# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T10:57:59.058103+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52505324355
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2877ba7c198c0ea89236c752ebc0c52638d529f3 (atomic ledger/results publication)
**Ledger generation:** 5792 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09478 | 90.275 | 86.590 | +7.10% | -0.69% | 1.71x | 8.4 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 38.17 | 82.695 | 80.367 | +3.96% | -0.79% | 1.63x | 4.7 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3164 | 68.684 | 72.430 | +7.51% | +0.19% | 0.53x | 9.5 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00039176 | 66.894 | 56.510 | +5.37% | -0.92% | 2.98x | 26.3 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003506 | 60.166 | 48.161 | +0.34% | -0.60% | 4.60x | 8.6 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | KMNO/USD | 0.01867 | 58.907 | 59.071 | +6.26% | +1.08% | 0.45x | 32.2 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | ZEREBRO/USD | 0.02218 | 53.063 | 62.745 | +6.18% | -0.40% | 0.23x | 22.6 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.285967 | 51.607 | 41.006 | +0.59% | -0.11% | 2.11x | 1.5 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10845 | 51.544 | 52.698 | +1.73% | -0.64% | 1.21x | 8.3 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003269 | 47.902 | 52.706 | +3.09% | -0.40% | 0.72x | 3.1 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.2137 | 46.831 | 55.797 | +0.34% | -0.40% | 0.30x | 3.2 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ZAMA/USD | 0.0297 | 46.495 | 44.512 | +2.63% | -0.24% | 1.32x | 10.1 | 2026-12-29T10:57:52.404880+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 86.590 | 0.09478 | -0.69% | 1.71x |
| 2 | VVV/USD | 80.367 | 38.17 | -0.79% | 1.63x |
| 3 | GRASS/USD | 72.430 | 0.3164 | +0.19% | 0.53x |
| 4 | ZEREBRO/USD | 62.745 | 0.02218 | -0.40% | 0.23x |
| 5 | KMNO/USD | 59.071 | 0.01867 | +1.08% | 0.45x |
| 6 | AKE/USD | 56.510 | 0.00039176 | -0.92% | 2.98x |
| 7 | NEAR/USD | 55.797 | 2.2137 | -0.40% | 0.30x |
| 8 | PENGU/USD | 52.706 | 0.003269 | -0.40% | 0.72x |
| 9 | ALGO/USD | 52.698 | 0.10845 | -0.64% | 1.21x |
| 10 | PUMP/USD | 48.161 | 0.003506 | -0.60% | 4.60x |
| 11 | ZAMA/USD | 44.512 | 0.0297 | -0.24% | 1.32x |
| 12 | TRX/USD | 41.006 | 0.285967 | -0.11% | 2.11x |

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

- Persisted scans: 5792; predictions: 55596; observations: 3497780.
- Matured sampled outcomes across 1/6/24/48h: 169241; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52505324355 · **Generation:** 5792 · **Legacy run:** 52505324355
**Main quote time:** 2026-12-29T10:57:59.058103+00:00 · **Legacy report time:** 2026-12-29T10:58:32.189150+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09478 | 90.28 | -0.69% | 1.71x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 38.17 | 82.70 | -0.79% | 1.63x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.3164 | 68.68 | +0.19% | 0.53x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 4 | AKE/USD | 0.00039176 | 66.89 | -0.92% | 2.98x | MODERATE 53/100 | VERY_HIGH 78/100 | Watch |
| 5 | PUMP/USD | 0.003506 | 60.17 | -0.60% | 4.60x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | KMNO/USD | 0.01867 | 58.91 | +1.08% | 0.45x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 7 | ZEREBRO/USD | 0.02218 | 53.06 | -0.40% | 0.23x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 8 | TRX/USD | 0.285967 | 51.61 | -0.11% | 2.11x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | ALGO/USD | 0.10845 | 51.54 | -0.64% | 1.21x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | PENGU/USD | 0.003269 | 47.90 | -0.40% | 0.72x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | NEAR/USD | 2.2137 | 46.83 | -0.40% | 0.30x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ZAMA/USD | 0.0297 | 46.49 | -0.24% | 1.32x | WEAK 38/100 | VERY_HIGH 79/100 | Watch |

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
