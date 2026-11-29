# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T21:39:31.895044+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46312906186
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 996af4534615d1095c2ac46b8e58972181022fc4 (atomic ledger/results publication)
**Ledger generation:** 2356 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05447 | 77.420 | 76.300 | +3.44% | -0.51% | 1.37x | 5.5 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.95 | 77.156 | 67.164 | +1.96% | -1.00% | 7.16x | 3.1 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | MODERATE 69/100 | HIGH 65/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1155 | 73.357 | 67.671 | +8.55% | -1.86% | 2.82x | 17.3 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 4 | ZRO/USD | 1.118 | 62.275 | 66.014 | +5.47% | -1.24% | 1.24x | 17.9 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 5 | PUMP/USD | 0.002606 | 59.409 | 52.535 | +2.64% | -1.63% | 8.66x | 3.8 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 728.35 | 58.769 | 60.507 | +1.27% | -1.04% | 1.34x | 6.7 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | MODERATE 49/100 | HIGH 65/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.04981 | 58.250 | 67.685 | +6.41% | -1.19% | 0.65x | 16.1 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 29/100 | EXTREME 98/100 | Do nothing | WATCH |
| 8 | DRV/USD | 0.36594 | 50.808 | 65.935 | +5.80% | -1.92% | 0.45x | 16.1 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 25/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | TAO/USD | 182.6722 | 49.801 | 53.422 | +0.48% | -0.81% | 1.04x | 9.7 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DCR/USD | 10.449 | 42.588 | 42.410 | +1.73% | -0.11% | 1.07x | 1.0 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | BCH/USD | 212.06 | 41.481 | 41.840 | +0.30% | -1.70% | 1.81x | 5.2 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 41/100 | HIGH 65/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.393e-06 | 38.696 | 43.507 | +0.50% | -1.82% | 1.43x | 8.8 | 2026-11-29T21:39:23.580258+00:00 | Not calibrated | WEAK 39/100 | HIGH 65/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 76.300 | 0.05447 | -0.51% | 1.37x |
| 2 | TRUST/USD | 67.685 | 0.04981 | -1.19% | 0.65x |
| 3 | PONS/USD | 67.671 | 0.1155 | -1.86% | 2.82x |
| 4 | HYPE/USD | 67.164 | 63.95 | -1.00% | 7.16x |
| 5 | ZRO/USD | 66.014 | 1.118 | -1.24% | 1.24x |
| 6 | DRV/USD | 65.935 | 0.36594 | -1.92% | 0.45x |
| 7 | ZEC/USD | 60.507 | 728.35 | -1.04% | 1.34x |
| 8 | TAO/USD | 53.422 | 182.6722 | -0.81% | 1.04x |
| 9 | PUMP/USD | 52.535 | 0.002606 | -1.63% | 8.66x |
| 10 | PEPE/USD | 43.507 | 3.393e-06 | -1.82% | 1.43x |
| 11 | DCR/USD | 42.410 | 10.449 | -0.11% | 1.07x |
| 12 | BCH/USD | 41.840 | 212.06 | -1.70% | 1.81x |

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

- Persisted scans: 2356; predictions: 20685; observations: 1427218.
- Matured sampled outcomes across 1/6/24/48h: 52654; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46312906186 · **Generation:** 2356 · **Legacy run:** 46312906186
**Main quote time:** 2026-11-29T21:39:31.895044+00:00 · **Legacy report time:** 2026-11-29T21:40:35.962337+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05447 | 77.42 | -0.51% | 1.37x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 63.95 | 77.16 | -1.00% | 7.16x | MODERATE 69/100 | HIGH 65/100 | Watch |
| 3 | PONS/USD | 0.1155 | 73.36 | -1.86% | 2.82x | MODERATE 62/100 | VERY_HIGH 83/100 | Do nothing |
| 4 | ZRO/USD | 1.118 | 62.27 | -1.24% | 1.24x | WEAK 36/100 | VERY_HIGH 78/100 | Do nothing |
| 5 | PUMP/USD | 0.002606 | 59.41 | -1.63% | 8.66x | MODERATE 60/100 | VERY_HIGH 70/100 | Do nothing |
| 6 | ZEC/USD | 728.35 | 58.77 | -1.04% | 1.34x | MODERATE 49/100 | HIGH 65/100 | Watch |
| 7 | TRUST/USD | 0.04981 | 58.25 | -1.19% | 0.65x | WEAK 29/100 | EXTREME 98/100 | Do nothing |
| 8 | DRV/USD | 0.36594 | 50.81 | -1.92% | 0.45x | WEAK 25/100 | EXTREME 91/100 | Do nothing |
| 9 | TAO/USD | 182.6722 | 49.80 | -0.81% | 1.04x | WEAK 35/100 | HIGH 68/100 | Watch |
| 10 | DCR/USD | 10.449 | 42.59 | -0.11% | 1.07x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | BCH/USD | 212.06 | 41.48 | -1.70% | 1.81x | WEAK 41/100 | HIGH 65/100 | Do nothing |
| 12 | PEPE/USD | 3.393e-06 | 38.70 | -1.82% | 1.43x | WEAK 39/100 | HIGH 65/100 | Do nothing |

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
