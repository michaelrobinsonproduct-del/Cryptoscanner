# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T12:29:18.970358+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49795003790
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d57537538a8601e03abb471ef55276b3fa0057e3 (atomic ledger/results publication)
**Ledger generation:** 4380 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.492 | 83.962 | 91.974 | +6.40% | -0.15% | 0.27x | 9.4 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.01 | 80.974 | 76.562 | +3.19% | +0.49% | 1.20x | 1.6 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8164 | 79.649 | 72.428 | +7.70% | +0.72% | 1.36x | 14.7 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1002 | 79.376 | 61.349 | +3.94% | +0.61% | 2.78x | 20.0 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | TAO/USD | 150.8856 | 78.058 | 81.517 | +4.48% | -0.25% | 0.78x | 9.7 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LTC/USD | 41.03 | 75.040 | 61.020 | +1.03% | -0.15% | 2.48x | 2.4 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 55.37 | 68.538 | 61.120 | +1.00% | +0.24% | 1.62x | 1.8 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 619.57 | 67.917 | 51.852 | +0.42% | +0.21% | 2.75x | 12.1 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 9 | CC/USD | 0.07438 | 67.711 | 50.488 | +2.06% | +0.44% | 3.43x | 4.0 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1443 | 58.264 | 60.491 | +5.10% | +0.84% | 0.36x | 13.9 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 4.7167 | 57.360 | 63.375 | +7.26% | -0.21% | 0.51x | 31.7 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.003097 | 49.306 | 43.983 | +2.08% | +0.00% | 1.53x | 6.5 | 2026-12-16T12:29:09.611920+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.974 | 24.492 | -0.15% | 0.27x |
| 2 | TAO/USD | 81.517 | 150.8856 | -0.25% | 0.78x |
| 3 | HYPE/USD | 76.562 | 64.01 | +0.49% | 1.20x |
| 4 | TRUMP/USD | 72.428 | 0.8164 | +0.72% | 1.36x |
| 5 | PIEVERSE/USD | 63.375 | 4.7167 | -0.21% | 0.51x |
| 6 | ENA/USD | 61.349 | 0.1002 | +0.61% | 2.78x |
| 7 | SOL/USD | 61.120 | 55.37 | +0.24% | 1.62x |
| 8 | LTC/USD | 61.020 | 41.03 | -0.15% | 2.48x |
| 9 | PONS/USD | 60.491 | 0.1443 | +0.84% | 0.36x |
| 10 | ZEC/USD | 51.852 | 619.57 | +0.21% | 2.75x |
| 11 | CC/USD | 50.488 | 0.07438 | +0.44% | 3.43x |
| 12 | PENGU/USD | 43.983 | 0.003097 | +0.00% | 1.53x |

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

- Persisted scans: 4380; predictions: 42454; observations: 2648033.
- Matured sampled outcomes across 1/6/24/48h: 124745; gap abstentions: 39777. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49795003790 · **Generation:** 4380 · **Legacy run:** 49795003790
**Main quote time:** 2026-12-16T12:29:18.970358+00:00 · **Legacy report time:** 2026-12-16T12:29:53.204058+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.492 | 83.96 | -0.15% | 0.27x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | HYPE/USD ⭐ | 64.01 | 80.97 | +0.49% | 1.20x | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8164 | 79.65 | +0.72% | 1.36x | STRONG 90/100 | HIGH 66/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1002 | 79.38 | +0.61% | 2.78x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | TAO/USD | 150.8856 | 78.06 | -0.25% | 0.78x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | LTC/USD | 41.03 | 75.04 | -0.15% | 2.48x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 55.37 | 68.54 | +0.24% | 1.62x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD | 619.57 | 67.92 | +0.21% | 2.75x | STRONG 84/100 | HIGH 61/100 | Watch |
| 9 | CC/USD ⭐ | 0.07438 | 67.71 | +0.44% | 3.43x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 10 | PONS/USD | 0.1443 | 58.26 | +0.84% | 0.36x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 11 | PIEVERSE/USD | 4.7167 | 57.36 | -0.21% | 0.51x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 12 | PENGU/USD | 0.003097 | 49.31 | +0.00% | 1.53x | MODERATE 60/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1002 | 86.51 | +0.61% | 2.78x | 4667 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 63.95 | 85.13 | +0.49% | 1.20x | 17629 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | CC/USD ⭐ | 0.07469 | 78.33 | +0.44% | 3.43x | 6382 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD ⭐ | 0.8163 | 76.48 | +0.72% | 1.36x | 5629 | STRONG 93/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD, TRUMP/USD, ENA/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
