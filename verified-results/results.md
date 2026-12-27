# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T17:18:20.333460+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52142783133
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 907e264aa551dc180aa02e5d7bf10fab9424ac98 (atomic ledger/results publication)
**Ledger generation:** 5591 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003315 | 77.933 | 70.431 | +5.94% | +2.17% | 0.66x | 12.1 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.331 | 73.024 | 61.020 | +10.00% | +0.99% | 1.71x | 32.4 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71386 | 64.011 | 62.559 | +3.59% | +0.13% | 1.08x | 11.6 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1594.53 | 59.882 | 62.248 | +1.04% | +0.04% | 0.74x | 0.1 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 49879.7 | 58.562 | 63.248 | +1.18% | +0.06% | 0.50x | 0.0 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 60.53 | 57.939 | 61.300 | +1.02% | -0.02% | 0.67x | 1.7 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.0394 | 51.044 | 58.813 | +2.76% | -0.18% | 0.31x | 5.1 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ZEC/USD | 809.36 | 50.854 | 58.560 | +0.71% | -0.13% | 0.30x | 2.8 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XMR/USD | 393.64 | 50.214 | 57.685 | +1.16% | -0.17% | 0.34x | 10.9 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.573 | 46.193 | 44.559 | +0.49% | -0.05% | 1.19x | 3.5 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LTC/USD | 42.55 | 41.659 | 49.911 | +0.88% | +0.07% | 0.14x | 4.7 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.5749 | 40.325 | 45.959 | +0.68% | -0.27% | 0.57x | 5.0 | 2026-12-27T17:18:12.213155+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 70.431 | 0.003315 | +2.17% | 0.66x |
| 2 | XBT/USD | 63.248 | 49879.7 | +0.06% | 0.50x |
| 3 | DGAI/USD | 62.559 | 0.71386 | +0.13% | 1.08x |
| 4 | ETH/USD | 62.248 | 1594.53 | +0.04% | 0.74x |
| 5 | SOL/USD | 61.300 | 60.53 | -0.02% | 0.67x |
| 6 | RIVER/USD | 61.020 | 1.331 | +0.99% | 1.71x |
| 7 | NIGHT/USD | 58.813 | 0.0394 | -0.18% | 0.31x |
| 8 | ZEC/USD | 58.560 | 809.36 | -0.13% | 0.30x |
| 9 | XMR/USD | 57.685 | 393.64 | -0.17% | 0.34x |
| 10 | LTC/USD | 49.911 | 42.55 | +0.07% | 0.14x |
| 11 | UNI/USD | 45.959 | 4.5749 | -0.27% | 0.57x |
| 12 | SUI/USD | 44.559 | 0.573 | -0.05% | 1.19x |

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

- Persisted scans: 5591; predictions: 53964; observations: 3376259.
- Matured sampled outcomes across 1/6/24/48h: 163675; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52142783133 · **Generation:** 5591 · **Legacy run:** 52142783133
**Main quote time:** 2026-12-27T17:18:20.333460+00:00 · **Legacy report time:** 2026-12-27T17:18:51.938398+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003315 | 77.93 | +2.17% | 0.66x | MODERATE 64/100 | VERY_HIGH 81/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.331 | 73.02 | +0.99% | 1.71x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71386 | 64.01 | +0.13% | 1.08x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1594.53 | 59.88 | +0.04% | 0.74x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 49879.7 | 58.56 | +0.06% | 0.50x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 60.53 | 57.94 | -0.02% | 0.67x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NIGHT/USD | 0.0394 | 51.04 | -0.18% | 0.31x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ZEC/USD | 809.36 | 50.85 | -0.13% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XMR/USD | 393.64 | 50.21 | -0.17% | 0.34x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SUI/USD | 0.573 | 46.19 | -0.05% | 1.19x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | LTC/USD | 42.55 | 41.66 | +0.07% | 0.14x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.5749 | 40.32 | -0.27% | 0.57x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3288 | 74.30 | +0.99% | 1.71x | 2302 | STRONG 77/100 | VERY_HIGH 82/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.71373 | 73.55 | +0.13% | 1.08x | 37997 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** RIVER/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
