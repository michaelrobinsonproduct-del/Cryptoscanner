# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T20:40:21.785161+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51432077583
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4f49f837368adfd76efbfac43026c5e01a87b5f7 (atomic ledger/results publication)
**Ledger generation:** 5193 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.869 | 109.876 | 94.052 | +7.80% | +1.84% | 1.66x | 6.9 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002772 | 86.941 | 80.860 | +5.52% | -0.79% | 2.00x | 3.6 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 168.6457 | 76.919 | 55.803 | +0.80% | +1.22% | 13.51x | 9.5 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | RIVER/USD | 1.2206 | 65.520 | 63.449 | +9.47% | +0.04% | 1.19x | 28.0 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1269 | 64.284 | 70.539 | +4.36% | +0.32% | 0.22x | 15.8 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VIRTUAL/USD | 0.3075 | 49.744 | 53.392 | +3.99% | +0.59% | 0.34x | 13.0 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.1613 | 49.430 | 57.145 | +2.86% | -0.13% | 0.29x | 8.7 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.283716 | 36.911 | 41.835 | +0.27% | +0.20% | 0.41x | 1.5 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SKY/USD | 0.04517 | 31.230 | 40.631 | +1.26% | +0.07% | 0.03x | 6.6 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1347 | 30.656 | 30.084 | +0.37% | +0.37% | 0.87x | 7.4 | 2026-12-23T20:40:13.746833+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.052 | 31.869 | +1.84% | 1.66x |
| 2 | PUMP/USD | 80.860 | 0.002772 | -0.79% | 2.00x |
| 3 | ENA/USD | 70.539 | 0.1269 | +0.32% | 0.22x |
| 4 | RIVER/USD | 63.449 | 1.2206 | +0.04% | 1.19x |
| 5 | ONDO/USD | 57.145 | 0.1613 | -0.13% | 0.29x |
| 6 | TAO/USD | 55.803 | 168.6457 | +1.22% | 13.51x |
| 7 | VIRTUAL/USD | 53.392 | 0.3075 | +0.59% | 0.34x |
| 8 | TRX/USD | 41.835 | 0.283716 | +0.20% | 0.41x |
| 9 | SKY/USD | 40.631 | 0.04517 | +0.07% | 0.03x |
| 10 | PONS/USD | 30.084 | 0.1347 | +0.37% | 0.87x |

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

- Persisted scans: 5193; predictions: 50171; observations: 3136245.
- Matured sampled outcomes across 1/6/24/48h: 147953; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51432077583 · **Generation:** 5193 · **Legacy run:** 51432077583
**Main quote time:** 2026-12-23T20:40:21.785161+00:00 · **Legacy report time:** 2026-12-23T20:41:10.251686+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.869 | 109.88 | +1.84% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.002772 | 86.94 | -0.79% | 2.00x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD ⭐ | 168.6457 | 76.92 | +1.22% | 13.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD | 1.2206 | 65.52 | +0.04% | 1.19x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 5 | ENA/USD | 0.1269 | 64.28 | +0.32% | 0.22x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 6 | VIRTUAL/USD | 0.3075 | 49.74 | +0.59% | 0.34x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 7 | ONDO/USD | 0.1613 | 49.43 | -0.13% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.283716 | 36.91 | +0.20% | 0.41x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | SKY/USD | 0.04517 | 31.23 | +0.07% | 0.03x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 10 | PONS/USD | 0.1347 | 30.66 | +0.37% | 0.87x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.797 | 91.70 | +1.84% | 1.66x | 9311 | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 168.8435 | 59.64 | +1.22% | 13.51x | 11012 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
