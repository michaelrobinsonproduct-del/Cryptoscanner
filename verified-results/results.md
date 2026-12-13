# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T13:25:21.139345+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49114577231
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 315a56c6bd951e6535176bf569f62811ac4e0464 (atomic ledger/results publication)
**Ledger generation:** 4008 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78292 | 75.362 | 59.787 | +0.74% | +0.12% | 5.33x | 0.8 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9195 | 74.972 | 60.737 | +3.51% | -0.15% | 3.11x | 7.4 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.21 | 73.581 | 76.851 | +3.24% | +0.16% | 0.59x | 1.6 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.86896 | 71.083 | 73.185 | +5.20% | -0.45% | 1.01x | 16.4 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ZEC/USD | 720.06 | 68.312 | 58.866 | +0.85% | -0.01% | 1.95x | 4.2 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1474.56 | 67.693 | 63.155 | +1.17% | +0.09% | 1.41x | 0.1 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5145 | 63.147 | 64.900 | +1.67% | -0.03% | 0.84x | 3.6 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.7427 | 61.783 | 67.752 | +11.12% | -0.76% | 0.78x | 20.7 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | SOL/USD | 57.42 | 58.760 | 58.175 | +0.58% | +0.00% | 1.06x | 1.7 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.12449 | 55.092 | 48.409 | +1.28% | -0.01% | 1.67x | 5.3 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 47759.3 | 54.163 | 57.292 | +0.33% | +0.13% | 0.62x | 0.0 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.0475 | 52.565 | 40.333 | +1.37% | +0.00% | 2.22x | 4.2 | 2026-12-13T13:25:12.560606+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 76.851 | 61.21 | +0.16% | 0.59x |
| 2 | DGAI/USD | 73.185 | 0.86896 | -0.45% | 1.01x |
| 3 | PIEVERSE/USD | 67.752 | 4.7427 | -0.76% | 0.78x |
| 4 | NEAR/USD | 64.900 | 2.5145 | -0.03% | 0.84x |
| 5 | ETH/USD | 63.155 | 1474.56 | +0.09% | 1.41x |
| 6 | UNI/USD | 60.737 | 3.9195 | -0.15% | 3.11x |
| 7 | XRP/USD | 59.787 | 0.78292 | +0.12% | 5.33x |
| 8 | ZEC/USD | 58.866 | 720.06 | -0.01% | 1.95x |
| 9 | SOL/USD | 58.175 | 57.42 | +0.00% | 1.06x |
| 10 | XBT/USD | 57.292 | 47759.3 | +0.13% | 0.62x |
| 11 | XLM/USD | 48.409 | 0.12449 | -0.01% | 1.67x |
| 12 | HBAR/USD | 40.333 | 0.0475 | +0.00% | 2.22x |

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

- Persisted scans: 4008; predictions: 38324; observations: 2425172.
- Matured sampled outcomes across 1/6/24/48h: 112399; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 950 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49114577231 · **Generation:** 4008 · **Legacy run:** 49114577231
**Main quote time:** 2026-12-13T13:25:21.139345+00:00 · **Legacy report time:** 2026-12-13T13:25:59.617513+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.78292 | 75.36 | +0.12% | 5.33x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD | 3.9195 | 74.97 | -0.15% | 3.11x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 61.21 | 73.58 | +0.16% | 0.59x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD | 0.86896 | 71.08 | -0.45% | 1.01x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 5 | ZEC/USD | 720.06 | 68.31 | -0.01% | 1.95x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD ⭐ | 1474.56 | 67.69 | +0.09% | 1.41x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.5145 | 63.15 | -0.03% | 0.84x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | PIEVERSE/USD | 4.7427 | 61.78 | -0.76% | 0.78x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 9 | SOL/USD | 57.42 | 58.76 | +0.00% | 1.06x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.12449 | 55.09 | -0.01% | 1.67x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 47759.3 | 54.16 | +0.13% | 0.62x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.0475 | 52.57 | +0.00% | 2.22x | STRONG 71/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1473.98 | 64.75 | +0.09% | 1.41x | 28245 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
