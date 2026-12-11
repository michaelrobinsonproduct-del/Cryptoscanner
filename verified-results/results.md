# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T20:50:56.990555+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48871977381
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e254b928939f94940cc8ba444662fda53d22453 (atomic ledger/results publication)
**Ledger generation:** 3830 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.122502 | 100.239 | 81.377 | +4.44% | +0.77% | 11.87x | 4.7 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 38.35 | 96.263 | 98.695 | +6.44% | +1.02% | 0.25x | 2.6 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09976 | 79.062 | 72.680 | +3.31% | -0.22% | 1.75x | 11.0 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025548 | 71.311 | 74.514 | +10.07% | +0.28% | 0.54x | 3.1 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3262 | 68.088 | 75.235 | +7.34% | +0.31% | 0.13x | 18.4 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.546 | 65.656 | 64.708 | +5.46% | +0.29% | 0.95x | 18.2 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5742 | 64.760 | 59.040 | +0.70% | +0.09% | 1.53x | 1.7 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1172 | 64.014 | 71.809 | +10.98% | -0.42% | 0.43x | 8.5 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | TON/USD | 0.781 | 59.931 | 55.050 | +5.11% | +0.13% | 1.42x | 25.7 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | BCH/USD | 188.41 | 55.824 | 59.941 | +3.68% | +0.42% | 0.38x | 5.8 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XAUT/USD | 3697.2 | 55.587 | 41.100 | +1.10% | -0.10% | 3.72x | 0.3 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TAO/USD | 145.3247 | 51.751 | 52.391 | +0.46% | +0.26% | 0.81x | 6.7 | 2026-12-11T20:50:50.114458+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 98.695 | 38.35 | +1.02% | 0.25x |
| 2 | XLM/USD | 81.377 | 0.122502 | +0.77% | 11.87x |
| 3 | GRASS/USD | 75.235 | 0.3262 | +0.31% | 0.13x |
| 4 | SENT/USD | 74.514 | 0.025548 | +0.28% | 0.54x |
| 5 | ALGO/USD | 72.680 | 0.09976 | -0.22% | 1.75x |
| 6 | PONS/USD | 71.809 | 0.1172 | -0.42% | 0.43x |
| 7 | PEARL/USD | 64.708 | 1.546 | +0.29% | 0.95x |
| 8 | BCH/USD | 59.941 | 188.41 | +0.42% | 0.38x |
| 9 | SUI/USD | 59.040 | 0.5742 | +0.09% | 1.53x |
| 10 | TON/USD | 55.050 | 0.781 | +0.13% | 1.42x |
| 11 | TAO/USD | 52.391 | 145.3247 | +0.26% | 0.81x |
| 12 | XAUT/USD | 41.100 | 3697.2 | -0.10% | 3.72x |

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

- Persisted scans: 3830; predictions: 36211; observations: 2318126.
- Matured sampled outcomes across 1/6/24/48h: 104062; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 740 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48871977381 · **Generation:** 3830 · **Legacy run:** 48871977381
**Main quote time:** 2026-12-11T20:50:56.990555+00:00 · **Legacy report time:** 2026-12-11T20:51:33.731613+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.122502 | 100.24 | +0.77% | 11.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 38.35 | 96.26 | +1.02% | 0.25x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | ALGO/USD | 0.09976 | 79.06 | -0.22% | 1.75x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 4 | SENT/USD | 0.025548 | 71.31 | +0.28% | 0.54x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 5 | GRASS/USD | 0.3262 | 68.09 | +0.31% | 0.13x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEARL/USD | 1.546 | 65.66 | +0.29% | 0.95x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 7 | SUI/USD | 0.5742 | 64.76 | +0.09% | 1.53x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 8 | PONS/USD | 0.1172 | 64.01 | -0.42% | 0.43x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 9 | TON/USD ⭐ | 0.781 | 59.93 | +0.13% | 1.42x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 10 | BCH/USD | 188.41 | 55.82 | +0.42% | 0.38x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | XAUT/USD | 3697.2 | 55.59 | -0.10% | 3.72x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | TAO/USD | 145.3247 | 51.75 | +0.26% | 0.81x | MODERATE 56/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.122492 | 100.00 | +0.77% | 11.87x | 10612 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TON/USD ⭐ | 0.78 | 66.03 | +0.13% | 1.42x | 1763 | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** XLM/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
