# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T18:23:47.804527+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52584286394
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 63f7e2a705b1a2c59954bd44cc24f62d1de52142 (atomic ledger/results publication)
**Ledger generation:** 5836 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.114 | 85.905 | 95.171 | +6.93% | -0.17% | 0.16x | 9.7 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | GENIUS/USD | 0.2086 | 80.833 | 63.859 | +10.20% | +1.31% | 2.04x | 24.0 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ZEC/USD | 848.2 | 71.391 | 78.698 | +3.81% | -0.61% | 0.57x | 6.0 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CAP/USD | 0.104367 | 71.204 | 63.079 | +4.59% | +0.28% | 1.67x | 4.1 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | NEAR/USD | 2.2661 | 64.618 | 69.813 | +2.72% | +0.22% | 0.37x | 8.4 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZRX/USD | 0.06524 | 62.500 | 67.660 | +7.57% | +0.12% | 0.42x | 19.9 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | RIVER/USD | 1.5608 | 60.590 | 62.460 | +10.83% | +0.17% | 0.73x | 31.4 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | WEAK 40/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.09088 | 56.463 | 63.878 | +2.69% | -0.21% | 0.36x | 1.1 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.286073 | 51.005 | 40.808 | +0.63% | -0.01% | 2.03x | 2.1 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.3938 | 50.142 | 54.841 | +2.64% | +0.09% | 0.48x | 0.7 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 394.46 | 43.101 | 44.745 | +0.32% | -0.19% | 0.93x | 7.3 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.003247 | 43.092 | 51.790 | +2.40% | -0.61% | 0.44x | 9.3 | 2026-12-29T18:23:40.616662+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.171 | 0.114 | -0.17% | 0.16x |
| 2 | ZEC/USD | 78.698 | 848.2 | -0.61% | 0.57x |
| 3 | NEAR/USD | 69.813 | 2.2661 | +0.22% | 0.37x |
| 4 | ZRX/USD | 67.660 | 0.06524 | +0.12% | 0.42x |
| 5 | CC/USD | 63.878 | 0.09088 | -0.21% | 0.36x |
| 6 | GENIUS/USD | 63.859 | 0.2086 | +1.31% | 2.04x |
| 7 | CAP/USD | 63.079 | 0.104367 | +0.28% | 1.67x |
| 8 | RIVER/USD | 62.460 | 1.5608 | +0.17% | 0.73x |
| 9 | PEARL/USD | 54.841 | 1.3938 | +0.09% | 0.48x |
| 10 | PENGU/USD | 51.790 | 0.003247 | -0.61% | 0.44x |
| 11 | XMR/USD | 44.745 | 394.46 | -0.19% | 0.93x |
| 12 | TRX/USD | 40.808 | 0.286073 | -0.01% | 2.03x |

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

- Persisted scans: 5836; predictions: 56103; observations: 3524390.
- Matured sampled outcomes across 1/6/24/48h: 170805; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52584286394 · **Generation:** 5836 · **Legacy run:** 52584286394
**Main quote time:** 2026-12-29T18:23:47.804527+00:00 · **Legacy report time:** 2026-12-29T18:24:30.938876+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.114 | 85.90 | -0.17% | 0.16x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 2 | GENIUS/USD | 0.2086 | 80.83 | +1.31% | 2.04x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD | 848.2 | 71.39 | -0.61% | 0.57x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 4 | CAP/USD ⭐ | 0.104367 | 71.20 | +0.28% | 1.67x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 5 | NEAR/USD | 2.2661 | 64.62 | +0.22% | 0.37x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZRX/USD | 0.06524 | 62.50 | +0.12% | 0.42x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 7 | RIVER/USD | 1.5608 | 60.59 | +0.17% | 0.73x | WEAK 40/100 | EXTREME 87/100 | Do nothing |
| 8 | CC/USD | 0.09088 | 56.46 | -0.21% | 0.36x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.286073 | 51.00 | -0.01% | 2.03x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 10 | PEARL/USD | 1.3938 | 50.14 | +0.09% | 0.48x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 394.46 | 43.10 | -0.19% | 0.93x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 12 | PENGU/USD | 0.003247 | 43.09 | -0.61% | 0.44x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06108 | 85.56 | +0.25% | 2.36x | 9383 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.104367 | 81.90 | +0.28% | 1.67x | 4590 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
