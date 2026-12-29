# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:07:58.974510+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52506952600
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c743591982d16def580fec50a95b199981a0e06f (atomic ledger/results publication)
**Ledger generation:** 5793 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09481 | 78.692 | 88.616 | +7.13% | -0.65% | 0.33x | 4.2 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00040104 | 76.101 | 59.629 | +7.87% | +2.00% | 1.65x | 35.0 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3153 | 63.478 | 70.830 | +7.14% | -0.57% | 0.55x | 12.7 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | KMNO/USD | 0.01838 | 59.064 | 55.500 | +4.61% | -2.29% | 3.25x | 16.3 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.285892 | 55.522 | 41.329 | +0.56% | -0.16% | 5.96x | 1.0 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 37.78 | 54.906 | 58.601 | +2.90% | -0.55% | 0.91x | 33.4 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.1082 | 52.797 | 51.430 | +1.49% | +0.50% | 0.89x | 7.4 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2145 | 52.316 | 55.378 | +0.38% | +0.12% | 0.63x | 4.5 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEREBRO/USD | 0.02198 | 48.675 | 58.259 | +5.22% | -0.86% | 0.47x | 18.2 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 24/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.003289 | 48.473 | 52.567 | +3.72% | +0.03% | 0.58x | 12.2 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.02964 | 44.062 | 46.428 | +2.42% | -0.17% | 0.85x | 3.4 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | STBL/USD | 0.01348 | 31.532 | 28.714 | +1.35% | -2.44% | 7.79x | 23.0 | 2026-12-29T11:07:52.397237+00:00 | Not calibrated | WEAK 36/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.616 | 0.09481 | -0.65% | 0.33x |
| 2 | GRASS/USD | 70.830 | 0.3153 | -0.57% | 0.55x |
| 3 | AKE/USD | 59.629 | 0.00040104 | +2.00% | 1.65x |
| 4 | VVV/USD | 58.601 | 37.78 | -0.55% | 0.91x |
| 5 | ZEREBRO/USD | 58.259 | 0.02198 | -0.86% | 0.47x |
| 6 | KMNO/USD | 55.500 | 0.01838 | -2.29% | 3.25x |
| 7 | NEAR/USD | 55.378 | 2.2145 | +0.12% | 0.63x |
| 8 | PENGU/USD | 52.567 | 0.003289 | +0.03% | 0.58x |
| 9 | ALGO/USD | 51.430 | 0.1082 | +0.50% | 0.89x |
| 10 | ZAMA/USD | 46.428 | 0.02964 | -0.17% | 0.85x |
| 11 | TRX/USD | 41.329 | 0.285892 | -0.16% | 5.96x |
| 12 | STBL/USD | 28.714 | 0.01348 | -2.44% | 7.79x |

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

- Persisted scans: 5793; predictions: 55608; observations: 3498385.
- Matured sampled outcomes across 1/6/24/48h: 169270; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52506952600 · **Generation:** 5793 · **Legacy run:** 52506952600
**Main quote time:** 2026-12-29T11:07:58.974510+00:00 · **Legacy report time:** 2026-12-29T11:08:32.524931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09481 | 78.69 | -0.65% | 0.33x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00040104 | 76.10 | +2.00% | 1.65x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | GRASS/USD | 0.3153 | 63.48 | -0.57% | 0.55x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 4 | KMNO/USD | 0.01838 | 59.06 | -2.29% | 3.25x | MODERATE 55/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | TRX/USD | 0.285892 | 55.52 | -0.16% | 5.96x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 37.78 | 54.91 | -0.55% | 0.91x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | ALGO/USD | 0.1082 | 52.80 | +0.50% | 0.89x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.2145 | 52.32 | +0.12% | 0.63x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEREBRO/USD | 0.02198 | 48.68 | -0.86% | 0.47x | WEAK 24/100 | EXTREME 94/100 | Do nothing |
| 10 | PENGU/USD | 0.003289 | 48.47 | +0.03% | 0.58x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 11 | ZAMA/USD | 0.02964 | 44.06 | -0.17% | 0.85x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | STBL/USD | 0.01348 | 31.53 | -2.44% | 7.79x | WEAK 36/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00039895 | 79.86 | +2.00% | 1.65x | 6305 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
