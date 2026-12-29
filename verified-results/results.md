# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:28:27.228584+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52510265267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e14f543542dbc6e9141117581dd9825a5006825d (atomic ledger/results publication)
**Ledger generation:** 5795 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09522 | 81.687 | 86.796 | +7.59% | +0.28% | 0.35x | 8.4 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZRX/USD | 0.06619 | 80.661 | 63.155 | +9.13% | +0.50% | 2.67x | 28.7 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 38.184 | 77.553 | 78.408 | +4.00% | -0.03% | 0.93x | 9.2 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2271 | 74.703 | 59.387 | +0.95% | +0.06% | 3.54x | 4.5 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003335 | 70.946 | 65.990 | +5.17% | +0.85% | 1.07x | 6.0 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ZEREBRO/USD | 0.02213 | 70.778 | 63.347 | +5.94% | +0.36% | 1.56x | 18.1 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.3177 | 68.966 | 69.294 | +7.95% | -0.47% | 1.20x | 15.8 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | KMNO/USD | 0.01837 | 64.954 | 52.397 | +4.55% | -0.49% | 5.73x | 21.7 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | AKE/USD | 0.00040351 | 63.989 | 60.018 | +8.53% | +1.26% | 0.77x | 34.3 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.02974 | 58.175 | 48.864 | +2.76% | +0.07% | 1.90x | 3.4 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 11 | TRX/USD | 0.285851 | 55.289 | 41.162 | +0.55% | -0.09% | 2.46x | 1.1 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.10868 | 52.283 | 52.833 | +1.94% | +0.13% | 0.88x | 11.1 | 2026-12-29T11:28:21.235296+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 86.796 | 0.09522 | +0.28% | 0.35x |
| 2 | VVV/USD | 78.408 | 38.184 | -0.03% | 0.93x |
| 3 | GRASS/USD | 69.294 | 0.3177 | -0.47% | 1.20x |
| 4 | PENGU/USD | 65.990 | 0.003335 | +0.85% | 1.07x |
| 5 | ZEREBRO/USD | 63.347 | 0.02213 | +0.36% | 1.56x |
| 6 | ZRX/USD | 63.155 | 0.06619 | +0.50% | 2.67x |
| 7 | AKE/USD | 60.018 | 0.00040351 | +1.26% | 0.77x |
| 8 | NEAR/USD | 59.387 | 2.2271 | +0.06% | 3.54x |
| 9 | ALGO/USD | 52.833 | 0.10868 | +0.13% | 0.88x |
| 10 | KMNO/USD | 52.397 | 0.01837 | -0.49% | 5.73x |
| 11 | ZAMA/USD | 48.864 | 0.02974 | +0.07% | 1.90x |
| 12 | TRX/USD | 41.162 | 0.285851 | -0.09% | 2.46x |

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

- Persisted scans: 5795; predictions: 55632; observations: 3499594.
- Matured sampled outcomes across 1/6/24/48h: 169347; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52510265267 · **Generation:** 5795 · **Legacy run:** 52510265267
**Main quote time:** 2026-12-29T11:28:27.228584+00:00 · **Legacy report time:** 2026-12-29T11:29:08.729027+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09522 | 81.69 | +0.28% | 0.35x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZRX/USD ⭐ | 0.06619 | 80.66 | +0.50% | 2.67x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD | 38.184 | 77.55 | -0.03% | 0.93x | WEAK 44/100 | HIGH 68/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2271 | 74.70 | +0.06% | 3.54x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | PENGU/USD ⭐ | 0.003335 | 70.95 | +0.85% | 1.07x | STRONG 80/100 | HIGH 67/100 | Watch |
| 6 | ZEREBRO/USD ⭐ | 0.02213 | 70.78 | +0.36% | 1.56x | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 7 | GRASS/USD | 0.3177 | 68.97 | -0.47% | 1.20x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 8 | KMNO/USD | 0.01837 | 64.95 | -0.49% | 5.73x | MODERATE 52/100 | EXTREME 85/100 | Do nothing |
| 9 | AKE/USD | 0.00040351 | 63.99 | +1.26% | 0.77x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 10 | ZAMA/USD | 0.02974 | 58.18 | +0.07% | 1.90x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 11 | TRX/USD | 0.285851 | 55.29 | -0.09% | 2.46x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | ALGO/USD | 0.10868 | 52.28 | +0.13% | 0.88x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZRX/USD ⭐ | 0.06619 | 79.67 | +0.50% | 2.67x | 3026 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003343 | 73.84 | +0.85% | 1.07x | 2198 | STRONG 82/100 | HIGH 67/100 | Watch |
| 3 | PROS/USD | 0.583 | 66.79 | +1.35% | 1.62x | 2174 | STRONG 78/100 | HIGH 67/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2275 | 62.79 | +0.06% | 3.54x | 12181 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ZEREBRO/USD ⭐ | 0.02213 | 61.63 | +0.36% | 1.56x | 1175 | STRONG 76/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ZRX/USD, NEAR/USD, PENGU/USD, ZEREBRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
