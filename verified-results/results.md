# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T23:40:40.960009+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51463832267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88e0c4ab5a03434e961e052d9318349897de0f3c (atomic ledger/results publication)
**Ledger generation:** 5209 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002781 | 89.666 | 76.638 | +5.86% | -0.39% | 2.59x | 10.8 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 32.242 | 89.113 | 88.416 | +9.07% | +0.50% | 0.82x | 8.7 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16138 | 71.994 | 55.127 | +2.91% | +0.37% | 2.66x | 8.7 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 167.8223 | 68.644 | 55.510 | +0.30% | +0.05% | 2.29x | 3.2 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1265 | 63.005 | 67.407 | +4.03% | +0.56% | 0.28x | 7.9 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | KAT/USD | 0.002389 | 58.545 | 46.249 | +3.06% | -0.54% | 25.51x | 12.6 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PONS/USD | 0.136 | 55.083 | 36.752 | +1.34% | +0.67% | 3.77x | 7.3 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2567 | 43.589 | 51.400 | +3.05% | +0.16% | 0.14x | 11.7 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | TRX/USD | 0.28401 | 35.752 | 42.009 | +0.37% | -0.15% | 0.45x | 2.1 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.003256 | 34.332 | 35.297 | +0.77% | +0.37% | 0.72x | 3.1 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | PAXG/USD | 3599.98 | 28.006 | 37.647 | +0.34% | +0.05% | 0.01x | 1.3 | 2026-12-23T23:40:33.336998+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.416 | 32.242 | +0.50% | 0.82x |
| 2 | PUMP/USD | 76.638 | 0.002781 | -0.39% | 2.59x |
| 3 | ENA/USD | 67.407 | 0.1265 | +0.56% | 0.28x |
| 4 | TAO/USD | 55.510 | 167.8223 | +0.05% | 2.29x |
| 5 | ONDO/USD | 55.127 | 0.16138 | +0.37% | 2.66x |
| 6 | WLD/USD | 51.400 | 0.2567 | +0.16% | 0.14x |
| 7 | KAT/USD | 46.249 | 0.002389 | -0.54% | 25.51x |
| 8 | TRX/USD | 42.009 | 0.28401 | -0.15% | 0.45x |
| 9 | PAXG/USD | 37.647 | 3599.98 | +0.05% | 0.01x |
| 10 | PONS/USD | 36.752 | 0.136 | +0.67% | 3.77x |
| 11 | PENGU/USD | 35.297 | 0.003256 | +0.37% | 0.72x |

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

- Persisted scans: 5209; predictions: 50345; observations: 3145864.
- Matured sampled outcomes across 1/6/24/48h: 148515; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51463832267 · **Generation:** 5209 · **Legacy run:** 51463832267
**Main quote time:** 2026-12-23T23:40:40.960009+00:00 · **Legacy report time:** 2026-12-23T23:41:42.569836+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002781 | 89.67 | -0.39% | 2.59x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 32.242 | 89.11 | +0.50% | 0.82x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.16138 | 71.99 | +0.37% | 2.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 167.8223 | 68.64 | +0.05% | 2.29x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD | 0.1265 | 63.01 | +0.56% | 0.28x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | KAT/USD | 0.002389 | 58.54 | -0.54% | 25.51x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 7 | PONS/USD | 0.136 | 55.08 | +0.67% | 3.77x | STRONG 83/100 | HIGH 67/100 | Watch |
| 8 | WLD/USD | 0.2567 | 43.59 | +0.16% | 0.14x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 9 | TRX/USD | 0.28401 | 35.75 | -0.15% | 0.45x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PENGU/USD | 0.003256 | 34.33 | +0.37% | 0.72x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 11 | PAXG/USD | 3599.98 | 28.01 | +0.05% | 0.01x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.16138 | 70.11 | +0.37% | 2.66x | 8610 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
