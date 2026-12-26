# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T15:58:00.766460+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51970711911
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6dbceaeb1b58e706ddce8e9060a183a4ebb87c6 (atomic ledger/results publication)
**Ledger generation:** 5488 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5531 | 81.392 | 73.667 | +11.38% | +2.60% | 0.47x | 7.3 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 2 | TAO/USD | 178.4789 | 66.777 | 70.040 | +2.73% | -0.29% | 0.82x | 8.2 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 33.159 | 64.373 | 49.072 | +2.20% | +0.06% | 6.67x | 5.1 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00918 | 59.801 | 65.091 | +6.74% | -0.22% | 0.58x | 21.8 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | WEAK 25/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.107466 | 54.819 | 55.000 | +2.56% | -0.12% | 1.04x | 4.1 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | CC/USD | 0.09016 | 54.267 | 44.404 | +1.63% | +0.97% | 1.50x | 10.0 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | AI/USD | 0.01213 | 46.981 | 31.155 | +1.76% | +0.17% | 4.50x | 24.8 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | CRV/USD | 0.14206 | 34.158 | 44.141 | +2.70% | -0.40% | 0.20x | 15.5 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | DCR/USD | 7.66 | 29.512 | 29.874 | +0.72% | +0.01% | 0.96x | 11.8 | 2026-12-26T15:57:55.358688+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 73.667 | 0.5531 | +2.60% | 0.47x |
| 2 | TAO/USD | 70.040 | 178.4789 | -0.29% | 0.82x |
| 3 | FUN/USD | 65.091 | 0.00918 | -0.22% | 0.58x |
| 4 | CAP/USD | 55.000 | 0.107466 | -0.12% | 1.04x |
| 5 | VVV/USD | 49.072 | 33.159 | +0.06% | 6.67x |
| 6 | CC/USD | 44.404 | 0.09016 | +0.97% | 1.50x |
| 7 | CRV/USD | 44.141 | 0.14206 | -0.40% | 0.20x |
| 8 | AI/USD | 31.155 | 0.01213 | +0.17% | 4.50x |
| 9 | DCR/USD | 29.874 | 7.66 | +0.01% | 0.96x |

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

- Persisted scans: 5488; predictions: 53147; observations: 3314072.
- Matured sampled outcomes across 1/6/24/48h: 160160; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51970711911 · **Generation:** 5488 · **Legacy run:** 51970711911
**Main quote time:** 2026-12-26T15:58:00.766460+00:00 · **Legacy report time:** 2026-12-26T15:58:25.391605+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.5531 | 81.39 | +2.60% | 0.47x | STRONG 71/100 | VERY_HIGH 75/100 | Watch |
| 2 | TAO/USD | 178.4789 | 66.78 | -0.29% | 0.82x | WEAK 38/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD ⭐ | 33.159 | 64.37 | +0.06% | 6.67x | STRONG 87/100 | HIGH 60/100 | Watch |
| 4 | FUN/USD | 0.00918 | 59.80 | -0.22% | 0.58x | WEAK 25/100 | EXTREME 100/100 | Do nothing |
| 5 | CAP/USD | 0.107466 | 54.82 | -0.12% | 1.04x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | CC/USD ⭐ | 0.09016 | 54.27 | +0.97% | 1.50x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 7 | AI/USD ⭐ | 0.01213 | 46.98 | +0.17% | 4.50x | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 8 | CRV/USD | 0.14206 | 34.16 | -0.40% | 0.20x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 9 | DCR/USD | 7.66 | 29.51 | +0.01% | 0.96x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.159 | 62.07 | +0.06% | 6.67x | 3123 | STRONG 86/100 | HIGH 60/100 | Watch |
| 2 | AI/USD ⭐ | 0.01213 | 52.36 | +0.17% | 4.50x | 4156 | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 3 | CC/USD ⭐ | 0.09016 | 51.30 | +0.97% | 1.50x | 10041 | STRONG 81/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, CC/USD, AI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
