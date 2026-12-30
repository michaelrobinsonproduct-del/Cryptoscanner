# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T19:39:49.580375+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52824647240
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e65381775c1abf8807244a85c8e8a09e909e17e5 (atomic ledger/results publication)
**Ledger generation:** 5976 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4586 | 113.309 | 97.153 | +7.86% | +0.94% | 2.15x | 5.7 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.701 | 94.346 | 81.802 | +4.16% | -0.40% | 2.45x | 4.7 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.09594 | 93.220 | 99.479 | +7.10% | -0.03% | 0.39x | 1.0 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZEC/USD | 939.04 | 90.483 | 98.350 | +8.58% | -0.06% | 0.25x | 3.3 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11601 | 81.579 | 66.579 | +2.09% | +0.00% | 4.23x | 6.0 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.00343 | 80.380 | 75.641 | +4.67% | -0.17% | 1.56x | 5.8 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04213 | 72.912 | 76.454 | +3.23% | +0.21% | 0.54x | 2.4 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1552.33 | 62.858 | 62.322 | +1.05% | -0.24% | 1.17x | 0.1 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AAVE/USD | 91.7 | 60.605 | 47.888 | +1.24% | -0.46% | 74.27x | 5.5 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 48227.8 | 56.337 | 57.975 | +0.43% | -0.09% | 0.88x | 0.0 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TIA/USD | 0.2372 | 41.049 | 31.529 | +0.38% | -0.17% | 2.04x | 4.2 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.814e-06 | 36.668 | 44.655 | +1.22% | +0.00% | 0.20x | 5.2 | 2026-12-30T19:39:41.464841+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.479 | 0.09594 | -0.03% | 0.39x |
| 2 | ZEC/USD | 98.350 | 939.04 | -0.06% | 0.25x |
| 3 | NEAR/USD | 97.153 | 2.4586 | +0.94% | 2.15x |
| 4 | UNI/USD | 81.802 | 4.701 | -0.40% | 2.45x |
| 5 | NIGHT/USD | 76.454 | 0.04213 | +0.21% | 0.54x |
| 6 | PENGU/USD | 75.641 | 0.00343 | -0.17% | 1.56x |
| 7 | ALGO/USD | 66.579 | 0.11601 | +0.00% | 4.23x |
| 8 | ETH/USD | 62.322 | 1552.33 | -0.24% | 1.17x |
| 9 | XBT/USD | 57.975 | 48227.8 | -0.09% | 0.88x |
| 10 | AAVE/USD | 47.888 | 91.7 | -0.46% | 74.27x |
| 11 | PEPE/USD | 44.655 | 3.814e-06 | +0.00% | 0.20x |
| 12 | TIA/USD | 31.529 | 0.2372 | -0.17% | 2.04x |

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

- Persisted scans: 5976; predictions: 57742; observations: 3608998.
- Matured sampled outcomes across 1/6/24/48h: 176336; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1175 (sampled only; not a success-rate estimate).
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

**Writer:** 52824647240 · **Generation:** 5976 · **Legacy run:** 52824647240
**Main quote time:** 2026-12-30T19:39:49.580375+00:00 · **Legacy report time:** 2026-12-30T19:40:25.488466+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.4586 | 113.31 | +0.94% | 2.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.701 | 94.35 | -0.40% | 2.45x | STRONG 87/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.09594 | 93.22 | -0.03% | 0.39x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZEC/USD ⭐ | 939.04 | 90.48 | -0.06% | 0.25x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 5 | ALGO/USD | 0.11601 | 81.58 | +0.00% | 4.23x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | PENGU/USD ⭐ | 0.00343 | 80.38 | -0.17% | 1.56x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.04213 | 72.91 | +0.21% | 0.54x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1552.33 | 62.86 | -0.24% | 1.17x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | AAVE/USD | 91.7 | 60.61 | -0.46% | 74.27x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 48227.8 | 56.34 | -0.09% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | TIA/USD | 0.2372 | 41.05 | -0.17% | 2.04x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 12 | PEPE/USD | 3.814e-06 | 36.67 | +0.00% | 0.20x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.6969 | 97.61 | +0.09% | 4.70x | 7274 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 938.28 | 89.06 | +0.07% | 1.04x | 46193 | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.00343 | 84.70 | +0.26% | 1.26x | 9274 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD | 0.1208 | 76.77 | +0.08% | 4.70x | 4260 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, ZEC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
