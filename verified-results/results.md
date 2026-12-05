# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T09:15:41.784435+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47502337335
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** dab061c395da523e0a3ba2593f776429da3480c3 (atomic ledger/results publication)
**Ledger generation:** 3108 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.748 | 97.514 | 82.447 | +8.53% | +0.01% | 3.27x | 1.3 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TON/USD | 0.738 | 89.160 | 71.435 | +7.42% | +0.55% | 5.64x | 27.2 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | BILL/USD | 0.003494 | 84.295 | 71.945 | +9.87% | +1.33% | 1.57x | 11.5 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.75447 | 83.619 | 72.690 | +2.60% | +0.32% | 1.93x | 1.1 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.04626 | 74.648 | 59.648 | +1.14% | +0.00% | 3.61x | 2.2 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.107304 | 73.772 | 77.027 | +3.43% | +0.13% | 0.61x | 4.0 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | BNB/USD | 444 | 73.571 | 76.927 | +3.33% | -0.22% | 0.78x | 2.7 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SUI/USD | 0.567 | 71.291 | 69.510 | +2.20% | -0.33% | 1.34x | 1.8 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ASTER/USD | 0.3605 | 66.966 | 73.747 | +5.89% | +0.17% | 0.24x | 13.6 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ENA/USD | 0.088 | 66.846 | 74.011 | +3.53% | -0.45% | 0.51x | 11.4 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | VVV/USD | 22.387 | 65.165 | 75.397 | +3.55% | -0.91% | 0.43x | 8.9 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | UNI/USD | 3.7994 | 60.090 | 67.558 | +2.17% | -0.85% | 0.68x | 5.3 | 2026-12-05T09:15:34.216036+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 82.447 | 0.748 | +0.01% | 3.27x |
| 2 | XLM/USD | 77.027 | 0.107304 | +0.13% | 0.61x |
| 3 | BNB/USD | 76.927 | 444 | -0.22% | 0.78x |
| 4 | VVV/USD | 75.397 | 22.387 | -0.91% | 0.43x |
| 5 | ENA/USD | 74.011 | 0.088 | -0.45% | 0.51x |
| 6 | ASTER/USD | 73.747 | 0.3605 | +0.17% | 0.24x |
| 7 | XRP/USD | 72.690 | 0.75447 | +0.32% | 1.93x |
| 8 | BILL/USD | 71.945 | 0.003494 | +1.33% | 1.57x |
| 9 | TON/USD | 71.435 | 0.738 | +0.55% | 5.64x |
| 10 | SUI/USD | 69.510 | 0.567 | -0.33% | 1.34x |
| 11 | UNI/USD | 67.558 | 3.7994 | -0.85% | 0.68x |
| 12 | NIGHT/USD | 59.648 | 0.04626 | +0.00% | 3.61x |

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

- Persisted scans: 3108; predictions: 28295; observations: 1884902.
- Matured sampled outcomes across 1/6/24/48h: 78113; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 417 (sampled only; not a success-rate estimate).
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

**Writer:** 47502337335 · **Generation:** 3108 · **Legacy run:** 47502337335
**Main quote time:** 2026-12-05T09:15:41.784435+00:00 · **Legacy report time:** 2026-12-05T09:16:16.775997+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.748 | 97.51 | +0.01% | 3.27x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | TON/USD ⭐ | 0.738 | 89.16 | +0.55% | 5.64x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | BILL/USD ⭐ | 0.003494 | 84.30 | +1.33% | 1.57x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.75447 | 83.62 | +0.32% | 1.93x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD | 0.04626 | 74.65 | +0.00% | 3.61x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.107304 | 73.77 | +0.13% | 0.61x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | BNB/USD | 444 | 73.57 | -0.22% | 0.78x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | SUI/USD | 0.567 | 71.29 | -0.33% | 1.34x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | ASTER/USD | 0.3605 | 66.97 | +0.17% | 0.24x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | ENA/USD | 0.088 | 66.85 | -0.45% | 0.51x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | VVV/USD | 22.387 | 65.17 | -0.91% | 0.43x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | UNI/USD | 3.7994 | 60.09 | -0.85% | 0.68x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 0.735 | 85.63 | +0.55% | 5.64x | 6812 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.75305 | 81.09 | +0.32% | 1.93x | 127806 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | BILL/USD ⭐ | 0.003483 | 77.87 | +1.33% | 1.57x | 3578 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TON/USD, BILL/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
