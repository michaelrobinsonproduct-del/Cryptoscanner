# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T16:38:35.510833+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49134031462
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8945d74318c684ac89a6516c9ecffa3de92dcad3 (atomic ledger/results publication)
**Ledger generation:** 4022 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.02 | 81.489 | 73.785 | +2.92% | -0.23% | 1.88x | 3.3 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9303 | 77.787 | 63.090 | +3.80% | -0.06% | 5.41x | 7.4 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 4.7572 | 77.193 | 65.102 | +11.46% | -0.58% | 3.46x | 24.6 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.666e-06 | 75.755 | 60.210 | +3.71% | +0.11% | 7.52x | 5.5 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78062 | 67.026 | 58.034 | +0.44% | -0.00% | 1.90x | 0.1 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 23.098 | 64.792 | 61.145 | +3.73% | -0.05% | 1.39x | 9.6 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1469.36 | 62.907 | 59.738 | +0.81% | -0.24% | 1.44x | 1.9 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.85535 | 62.559 | 64.702 | +3.55% | -0.28% | 0.92x | 9.6 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SOL/USD | 57.37 | 58.053 | 57.561 | +0.49% | -0.16% | 1.13x | 1.7 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.507 | 57.648 | 62.170 | +1.37% | -0.36% | 0.73x | 4.8 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 721.57 | 57.359 | 61.253 | +1.06% | -0.27% | 0.75x | 2.4 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 2.092 | 52.845 | 63.683 | +5.07% | -0.52% | 0.18x | 9.6 | 2026-12-13T16:38:29.373682+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 73.785 | 61.02 | -0.23% | 1.88x |
| 2 | PIEVERSE/USD | 65.102 | 4.7572 | -0.58% | 3.46x |
| 3 | DGAI/USD | 64.702 | 0.85535 | -0.28% | 0.92x |
| 4 | LIGHTER/USD | 63.683 | 2.092 | -0.52% | 0.18x |
| 5 | UNI/USD | 63.090 | 3.9303 | -0.06% | 5.41x |
| 6 | NEAR/USD | 62.170 | 2.507 | -0.36% | 0.73x |
| 7 | ZEC/USD | 61.253 | 721.57 | -0.27% | 0.75x |
| 8 | VVV/USD | 61.145 | 23.098 | -0.05% | 1.39x |
| 9 | PEPE/USD | 60.210 | 3.666e-06 | +0.11% | 7.52x |
| 10 | ETH/USD | 59.738 | 1469.36 | -0.24% | 1.44x |
| 11 | XRP/USD | 58.034 | 0.78062 | -0.00% | 1.90x |
| 12 | SOL/USD | 57.561 | 57.37 | -0.16% | 1.13x |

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

- Persisted scans: 4022; predictions: 38492; observations: 2433600.
- Matured sampled outcomes across 1/6/24/48h: 113107; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49134031462 · **Generation:** 4022 · **Legacy run:** 49134031462
**Main quote time:** 2026-12-13T16:38:35.510833+00:00 · **Legacy report time:** 2026-12-13T16:39:27.764226+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.02 | 81.49 | -0.23% | 1.88x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.9303 | 77.79 | -0.06% | 5.41x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | PIEVERSE/USD | 4.7572 | 77.19 | -0.58% | 3.46x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.666e-06 | 75.76 | +0.11% | 7.52x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.78062 | 67.03 | -0.00% | 1.90x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 23.098 | 64.79 | -0.05% | 1.39x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1469.36 | 62.91 | -0.24% | 1.44x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.85535 | 62.56 | -0.28% | 0.92x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | SOL/USD | 57.37 | 58.05 | -0.16% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | NEAR/USD | 2.507 | 57.65 | -0.36% | 0.73x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ZEC/USD | 721.57 | 57.36 | -0.27% | 0.75x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LIGHTER/USD | 2.092 | 52.85 | -0.52% | 0.18x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.645e-06 | 75.89 | +0.11% | 7.52x | 2650 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
