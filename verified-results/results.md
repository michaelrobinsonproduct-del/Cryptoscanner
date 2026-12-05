# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T19:20:43.002077+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47558437941
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ddf5957f0ab50b663c0b2fd9dcded8d080205d41 (atomic ledger/results publication)
**Ledger generation:** 3158 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.708 | 91.322 | 95.570 | +9.66% | +0.13% | 0.51x | 8.9 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PEPE/USD | 2.955e-06 | 91.131 | 92.031 | +6.26% | +0.03% | 0.89x | 13.5 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7449 | 83.942 | 80.750 | +8.08% | -0.05% | 1.35x | 1.3 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04569 | 73.690 | 79.367 | +3.79% | -0.48% | 0.67x | 4.4 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.107934 | 70.606 | 80.507 | +4.04% | -0.50% | 0.26x | 5.6 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04236 | 68.703 | 70.860 | +5.90% | -0.49% | 1.03x | 11.8 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | CC/USD | 0.06576 | 63.232 | 61.216 | +1.87% | +0.58% | 0.91x | 4.6 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 2.926 | 59.445 | 65.266 | +5.62% | -0.11% | 0.47x | 13.7 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | CT/USD | 0.1358 | 56.611 | 65.959 | +9.43% | -0.88% | 0.50x | 22.1 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.0871 | 54.741 | 66.554 | +2.47% | -0.57% | 0.10x | 11.5 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | FIL/USD | 0.3986 | 44.589 | 43.104 | +0.40% | +0.20% | 1.05x | 5.0 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PONS/USD | 0.081 | 44.018 | 40.181 | +2.14% | +0.74% | 1.01x | 12.3 | 2026-12-05T19:20:36.517890+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.570 | 23.708 | +0.13% | 0.51x |
| 2 | PEPE/USD | 92.031 | 2.955e-06 | +0.03% | 0.89x |
| 3 | TRUMP/USD | 80.750 | 0.7449 | -0.05% | 1.35x |
| 4 | XLM/USD | 80.507 | 0.107934 | -0.50% | 0.26x |
| 5 | HBAR/USD | 79.367 | 0.04569 | -0.48% | 0.67x |
| 6 | SKY/USD | 70.860 | 0.04236 | -0.49% | 1.03x |
| 7 | ENA/USD | 66.554 | 0.0871 | -0.57% | 0.10x |
| 8 | CT/USD | 65.959 | 0.1358 | -0.88% | 0.50x |
| 9 | PIEVERSE/USD | 65.266 | 2.926 | -0.11% | 0.47x |
| 10 | CC/USD | 61.216 | 0.06576 | +0.58% | 0.91x |
| 11 | FIL/USD | 43.104 | 0.3986 | +0.20% | 1.05x |
| 12 | PONS/USD | 40.181 | 0.081 | +0.74% | 1.01x |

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

- Persisted scans: 3158; predictions: 28861; observations: 1915252.
- Matured sampled outcomes across 1/6/24/48h: 80193; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 430 (sampled only; not a success-rate estimate).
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

**Writer:** 47558437941 · **Generation:** 3158 · **Legacy run:** 47558437941
**Main quote time:** 2026-12-05T19:20:43.002077+00:00 · **Legacy report time:** 2026-12-05T19:21:16.949731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.708 | 91.32 | +0.13% | 0.51x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | PEPE/USD | 2.955e-06 | 91.13 | +0.03% | 0.89x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 3 | TRUMP/USD | 0.7449 | 83.94 | -0.05% | 1.35x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 4 | HBAR/USD | 0.04569 | 73.69 | -0.48% | 0.67x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD | 0.107934 | 70.61 | -0.50% | 0.26x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | SKY/USD | 0.04236 | 68.70 | -0.49% | 1.03x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 7 | CC/USD | 0.06576 | 63.23 | +0.58% | 0.91x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | PIEVERSE/USD | 2.926 | 59.45 | -0.11% | 0.47x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 9 | CT/USD | 0.1358 | 56.61 | -0.88% | 0.50x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | ENA/USD | 0.0871 | 54.74 | -0.57% | 0.10x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | FIL/USD | 0.3986 | 44.59 | +0.20% | 1.05x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | PONS/USD | 0.081 | 44.02 | +0.74% | 1.01x | MODERATE 52/100 | VERY_HIGH 80/100 | Watch |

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
