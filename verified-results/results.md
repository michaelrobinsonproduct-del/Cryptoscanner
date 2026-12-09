# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T13:43:34.789943+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48313817272
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3cdcc13107a343352be7a734095e046ef8d5bb6f (atomic ledger/results publication)
**Ledger generation:** 3550 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.46 | 115.553 | 98.449 | +8.66% | +0.42% | 3.55x | 3.1 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 49872.3 | 90.016 | 93.155 | +5.45% | +0.04% | 0.67x | 0.0 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 796.69 | 88.188 | 75.201 | +3.50% | -0.40% | 2.70x | 8.7 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.0751 | 84.982 | 76.349 | +6.75% | -1.27% | 3.16x | 30.7 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | SOL/USD | 62.51 | 83.526 | 86.594 | +4.74% | +0.13% | 0.63x | 3.2 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DRV/USD | 0.32802 | 81.558 | 74.516 | +7.18% | +0.44% | 1.48x | 11.6 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ANTS/USD | 0.3229 | 81.364 | 76.944 | +7.13% | +0.37% | 1.26x | 6.2 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 8 | LTC/USD | 36.04 | 81.153 | 75.651 | +3.15% | -0.25% | 1.67x | 2.8 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1480.4 | 75.712 | 80.459 | +3.64% | +0.12% | 0.47x | 0.1 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81225 | 68.299 | 75.521 | +3.01% | -0.40% | 0.48x | 1.1 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | CC/USD | 0.07212 | 65.983 | 74.230 | +6.29% | -0.28% | 0.31x | 9.7 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | LINK/USD | 7.47388 | 64.386 | 71.119 | +2.86% | -0.02% | 0.34x | 7.8 | 2026-12-09T13:43:26.764513+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.449 | 64.46 | +0.42% | 3.55x |
| 2 | XBT/USD | 93.155 | 49872.3 | +0.04% | 0.67x |
| 3 | SOL/USD | 86.594 | 62.51 | +0.13% | 0.63x |
| 4 | ETH/USD | 80.459 | 1480.4 | +0.12% | 0.47x |
| 5 | ANTS/USD | 76.944 | 0.3229 | +0.37% | 1.26x |
| 6 | TRUST/USD | 76.349 | 0.0751 | -1.27% | 3.16x |
| 7 | LTC/USD | 75.651 | 36.04 | -0.25% | 1.67x |
| 8 | XRP/USD | 75.521 | 0.81225 | -0.40% | 0.48x |
| 9 | ZEC/USD | 75.201 | 796.69 | -0.40% | 2.70x |
| 10 | DRV/USD | 74.516 | 0.32802 | +0.44% | 1.48x |
| 11 | CC/USD | 74.230 | 0.07212 | -0.28% | 0.31x |
| 12 | LINK/USD | 71.119 | 7.47388 | -0.02% | 0.34x |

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

- Persisted scans: 3550; predictions: 33328; observations: 2151487.
- Matured sampled outcomes across 1/6/24/48h: 93674; gap abstentions: 36097. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48313817272 · **Generation:** 3550 · **Legacy run:** 48313817272
**Main quote time:** 2026-12-09T13:43:34.789943+00:00 · **Legacy report time:** 2026-12-09T13:44:12.361590+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.46 | 115.55 | +0.42% | 3.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD | 49872.3 | 90.02 | +0.04% | 0.67x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 796.69 | 88.19 | -0.40% | 2.70x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | TRUST/USD | 0.0751 | 84.98 | -1.27% | 3.16x | MODERATE 62/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | SOL/USD | 62.51 | 83.53 | +0.13% | 0.63x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | DRV/USD ⭐ | 0.32802 | 81.56 | +0.44% | 1.48x | STRONG 91/100 | HIGH 66/100 | Watch |
| 7 | ANTS/USD ⭐ | 0.3229 | 81.36 | +0.37% | 1.26x | STRONG 86/100 | HIGH 60/100 | Watch |
| 8 | LTC/USD | 36.04 | 81.15 | -0.25% | 1.67x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1480.4 | 75.71 | +0.12% | 0.47x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.81225 | 68.30 | -0.40% | 0.48x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | CC/USD | 0.07212 | 65.98 | -0.28% | 0.31x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 12 | LINK/USD | 7.47388 | 64.39 | -0.02% | 0.34x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.54 | 100.00 | +0.42% | 3.55x | 14556 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.002492 | 76.49 | +1.14% | 1.27x | 2485 | STRONG 73/100 | HIGH 60/100 | Watch |
| 3 | DRV/USD ⭐ | 0.32799 | 76.45 | +0.44% | 1.48x | 2825 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |
| 4 | ANTS/USD ⭐ | 0.3231 | 75.17 | +0.37% | 1.26x | 15269 | STRONG 83/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD, DRV/USD, ANTS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
