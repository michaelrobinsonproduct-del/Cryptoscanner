# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T16:15:41.627694+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49132226170
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 57a69eb4924b2281d9963509a19417945fa427f7 (atomic ledger/results publication)
**Ledger generation:** 4020 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.32 | 82.879 | 77.335 | +3.42% | -0.07% | 1.59x | 3.3 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9581 | 70.650 | 69.757 | +4.53% | -0.30% | 1.24x | 3.8 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.85772 | 65.766 | 64.137 | +3.84% | +0.29% | 1.02x | 14.8 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1476.3 | 65.052 | 63.990 | +1.29% | -0.23% | 1.22x | 0.1 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 5 | VVV/USD | 23.18 | 64.090 | 64.413 | +4.10% | +1.19% | 0.37x | 7.8 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 727.43 | 63.234 | 65.768 | +1.88% | -0.09% | 0.79x | 4.8 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.103 | 56.962 | 62.835 | +5.63% | +0.10% | 0.37x | 19.0 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | SOL/USD | 57.58 | 56.668 | 60.139 | +0.86% | -0.05% | 0.68x | 1.7 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.5119 | 54.905 | 63.563 | +1.56% | -0.46% | 0.37x | 4.8 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.78205 | 54.264 | 59.322 | +0.63% | -0.12% | 0.56x | 0.1 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5811 | 54.024 | 40.226 | +0.47% | -0.24% | 5.77x | 1.7 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XBT/USD | 47830.4 | 52.468 | 58.338 | +0.48% | +0.06% | 0.38x | 0.0 | 2026-12-13T16:15:35.091647+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 77.335 | 61.32 | -0.07% | 1.59x |
| 2 | UNI/USD | 69.757 | 3.9581 | -0.30% | 1.24x |
| 3 | ZEC/USD | 65.768 | 727.43 | -0.09% | 0.79x |
| 4 | VVV/USD | 64.413 | 23.18 | +1.19% | 0.37x |
| 5 | DGAI/USD | 64.137 | 0.85772 | +0.29% | 1.02x |
| 6 | ETH/USD | 63.990 | 1476.3 | -0.23% | 1.22x |
| 7 | NEAR/USD | 63.563 | 2.5119 | -0.46% | 0.37x |
| 8 | LIGHTER/USD | 62.835 | 2.103 | +0.10% | 0.37x |
| 9 | SOL/USD | 60.139 | 57.58 | -0.05% | 0.68x |
| 10 | XRP/USD | 59.322 | 0.78205 | -0.12% | 0.56x |
| 11 | XBT/USD | 58.338 | 47830.4 | +0.06% | 0.38x |
| 12 | SUI/USD | 40.226 | 0.5811 | -0.24% | 5.77x |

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

- Persisted scans: 4020; predictions: 38468; observations: 2432396.
- Matured sampled outcomes across 1/6/24/48h: 113023; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 960 (sampled only; not a success-rate estimate).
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

**Writer:** 49132226170 · **Generation:** 4020 · **Legacy run:** 49132226170
**Main quote time:** 2026-12-13T16:15:41.627694+00:00 · **Legacy report time:** 2026-12-13T16:16:26.687644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.32 | 82.88 | -0.07% | 1.59x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.9581 | 70.65 | -0.30% | 1.24x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.85772 | 65.77 | +0.29% | 1.02x | STRONG 73/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1476.3 | 65.05 | -0.23% | 1.22x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | VVV/USD | 23.18 | 64.09 | +1.19% | 0.37x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 727.43 | 63.23 | -0.09% | 0.79x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | LIGHTER/USD | 2.103 | 56.96 | +0.10% | 0.37x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 8 | SOL/USD | 57.58 | 56.67 | -0.05% | 0.68x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | NEAR/USD | 2.5119 | 54.90 | -0.46% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XRP/USD | 0.78205 | 54.26 | -0.12% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5811 | 54.02 | -0.24% | 5.77x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | XBT/USD | 47830.4 | 52.47 | +0.06% | 0.38x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.85763 | 79.59 | +0.29% | 1.02x | 36274 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | PIEVERSE/USD | 4.7955 | 77.78 | +0.86% | 4.73x | 2112 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
