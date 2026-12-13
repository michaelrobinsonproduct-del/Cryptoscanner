# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T20:15:43.500094+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49157765455
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e4eec95bef12f42e8ef5eb39dfc072d6bd3fefae (atomic ledger/results publication)
**Ledger generation:** 4037 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.59 | 96.018 | 81.342 | +3.88% | -0.06% | 3.57x | 1.6 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 728.2 | 80.920 | 67.284 | +1.99% | -0.27% | 2.89x | 3.3 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | KAS/USD | 0.02433 | 70.609 | 72.850 | +9.20% | +0.25% | 0.65x | 16.4 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ETH/USD | 1474.08 | 66.669 | 62.924 | +1.14% | -0.15% | 1.45x | 0.1 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78875 | 65.790 | 65.041 | +1.49% | -0.01% | 1.08x | 0.8 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.85669 | 61.743 | 62.779 | +3.71% | +0.01% | 0.89x | 15.6 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 57.71 | 60.642 | 61.736 | +1.09% | -0.19% | 0.99x | 1.7 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 47890.9 | 58.567 | 59.228 | +0.61% | -0.11% | 0.99x | 0.0 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | LTC/USD | 40.49 | 55.932 | 63.399 | +1.63% | -0.05% | 0.28x | 4.9 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.123978 | 51.414 | 37.645 | +0.43% | -0.25% | 3.95x | 5.5 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.276439 | 46.336 | 44.405 | +1.36% | +0.01% | 1.19x | 0.4 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XLM/USD | 0.123527 | 38.282 | 45.503 | +0.50% | -0.23% | 0.39x | 1.9 | 2026-12-13T20:15:36.773698+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.342 | 61.59 | -0.06% | 3.57x |
| 2 | KAS/USD | 72.850 | 0.02433 | +0.25% | 0.65x |
| 3 | ZEC/USD | 67.284 | 728.2 | -0.27% | 2.89x |
| 4 | XRP/USD | 65.041 | 0.78875 | -0.01% | 1.08x |
| 5 | LTC/USD | 63.399 | 40.49 | -0.05% | 0.28x |
| 6 | ETH/USD | 62.924 | 1474.08 | -0.15% | 1.45x |
| 7 | DGAI/USD | 62.779 | 0.85669 | +0.01% | 0.89x |
| 8 | SOL/USD | 61.736 | 57.71 | -0.19% | 0.99x |
| 9 | XBT/USD | 59.228 | 47890.9 | -0.11% | 0.99x |
| 10 | XLM/USD | 45.503 | 0.123527 | -0.23% | 0.39x |
| 11 | TRX/USD | 44.405 | 0.276439 | +0.01% | 1.19x |
| 12 | ADA/USD | 37.645 | 0.123978 | -0.25% | 3.95x |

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

- Persisted scans: 4037; predictions: 38672; observations: 2442630.
- Matured sampled outcomes across 1/6/24/48h: 113887; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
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

**Writer:** 49157765455 · **Generation:** 4037 · **Legacy run:** 49157765455
**Main quote time:** 2026-12-13T20:15:43.500094+00:00 · **Legacy report time:** 2026-12-13T20:16:30.550059+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.59 | 96.02 | -0.06% | 3.57x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 728.2 | 80.92 | -0.27% | 2.89x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | KAS/USD | 0.02433 | 70.61 | +0.25% | 0.65x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | ETH/USD | 1474.08 | 66.67 | -0.15% | 1.45x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78875 | 65.79 | -0.01% | 1.08x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | DGAI/USD | 0.85669 | 61.74 | +0.01% | 0.89x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 57.71 | 60.64 | -0.19% | 0.99x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 47890.9 | 58.57 | -0.11% | 0.99x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | LTC/USD | 40.49 | 55.93 | -0.05% | 0.28x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.123978 | 51.41 | -0.25% | 3.95x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.276439 | 46.34 | +0.01% | 1.19x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 12 | XLM/USD | 0.123527 | 38.28 | -0.23% | 0.39x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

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
