# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T13:45:33.614607+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47526191896
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5c1096feac0955274bc0e4fba25a413dd2ed08f7 (atomic ledger/results publication)
**Ledger generation:** 3131 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TON/USD | 0.736 | 89.111 | 72.047 | +7.13% | +4.69% | 0.36x | 27.2 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 65/100 | EXTREME 92/100 | Do nothing | WATCH |
| 2 | ASTER/USD | 0.36433 | 78.071 | 76.386 | +7.01% | +0.79% | 0.77x | 17.6 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 22.403 | 74.563 | 73.453 | +3.63% | +1.17% | 0.52x | 13.9 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | BILL/USD | 0.003378 | 63.389 | 68.913 | +6.23% | +0.03% | 0.43x | 14.7 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04139 | 54.044 | 55.033 | +3.48% | +1.50% | 0.15x | 9.7 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | XLM/USD | 0.10419 | 53.632 | 53.607 | +0.43% | +1.30% | 0.35x | 8.8 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AUD/USD | 0.65796 | 48.526 | 54.445 | +0.27% | +0.16% | 0.33x | 4.9 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CT/USD | 0.1292 | 44.693 | 48.789 | +4.11% | -3.15% | 2.17x | 23.2 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | WEAK 42/100 | EXTREME 89/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.82229 | 39.684 | 39.036 | +2.34% | +0.18% | 0.97x | 42.4 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 10 | TRUMP/USD | 0.7031 | 39.261 | 38.819 | +2.02% | +0.69% | 0.70x | 24.1 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | SENT/USD | 0.021097 | 38.079 | 31.559 | +0.48% | +0.95% | 1.18x | 5.7 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | MEGA/USD | 0.03475 | 29.726 | 29.166 | +1.34% | +0.90% | 0.61x | 23.0 | 2026-12-05T13:45:28.440637+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 76.386 | 0.36433 | +0.79% | 0.77x |
| 2 | VVV/USD | 73.453 | 22.403 | +1.17% | 0.52x |
| 3 | TON/USD | 72.047 | 0.736 | +4.69% | 0.36x |
| 4 | BILL/USD | 68.913 | 0.003378 | +0.03% | 0.43x |
| 5 | SKY/USD | 55.033 | 0.04139 | +1.50% | 0.15x |
| 6 | AUD/USD | 54.445 | 0.65796 | +0.16% | 0.33x |
| 7 | XLM/USD | 53.607 | 0.10419 | +1.30% | 0.35x |
| 8 | CT/USD | 48.789 | 0.1292 | -3.15% | 2.17x |
| 9 | DGAI/USD | 39.036 | 0.82229 | +0.18% | 0.97x |
| 10 | TRUMP/USD | 38.819 | 0.7031 | +0.69% | 0.70x |
| 11 | SENT/USD | 31.559 | 0.021097 | +0.95% | 1.18x |
| 12 | MEGA/USD | 29.166 | 0.03475 | +0.90% | 0.61x |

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

- Persisted scans: 3131; predictions: 28543; observations: 1898863.
- Matured sampled outcomes across 1/6/24/48h: 78954; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47526191896 · **Generation:** 3131 · **Legacy run:** 47526191896
**Main quote time:** 2026-12-05T13:45:33.614607+00:00 · **Legacy report time:** 2026-12-05T13:46:07.526602+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD | 0.736 | 89.11 | +4.69% | 0.36x | MODERATE 65/100 | EXTREME 92/100 | Do nothing |
| 2 | ASTER/USD | 0.36433 | 78.07 | +0.79% | 0.77x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD | 22.403 | 74.56 | +1.17% | 0.52x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | BILL/USD | 0.003378 | 63.39 | +0.03% | 0.43x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 5 | SKY/USD | 0.04139 | 54.04 | +1.50% | 0.15x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 6 | XLM/USD | 0.10419 | 53.63 | +1.30% | 0.35x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | AUD/USD | 0.65796 | 48.53 | +0.16% | 0.33x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | CT/USD | 0.1292 | 44.69 | -3.15% | 2.17x | WEAK 42/100 | EXTREME 89/100 | Do nothing |
| 9 | DGAI/USD | 0.82229 | 39.68 | +0.18% | 0.97x | WEAK 25/100 | VERY_HIGH 84/100 | Do nothing |
| 10 | TRUMP/USD | 0.7031 | 39.26 | +0.69% | 0.70x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 11 | SENT/USD ⭐ | 0.021097 | 38.08 | +0.95% | 1.18x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 12 | MEGA/USD | 0.03475 | 29.73 | +0.90% | 0.61x | WEAK 35/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ATOM/USD | 0.9509 | 40.34 | +1.17% | 2.71x | 4918 | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 2 | SENT/USD ⭐ | 0.021079 | 30.89 | +0.95% | 1.18x | 5903 | MODERATE 55/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
