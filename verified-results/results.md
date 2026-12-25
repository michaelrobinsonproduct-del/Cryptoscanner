# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T10:17:08.801553+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51768176677
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a7063cad5d127918b4942d7037696e525249473c (atomic ledger/results publication)
**Ledger generation:** 5367 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03866 | 84.604 | 90.665 | +6.47% | -0.10% | 0.45x | 2.6 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | BAT/USD | 0.06805 | 83.935 | 69.155 | +8.65% | -0.04% | 4.64x | 17.6 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XRP/USD | 0.82398 | 76.762 | 66.634 | +1.67% | +0.32% | 1.85x | 0.1 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 50347.2 | 73.858 | 71.560 | +2.37% | +0.05% | 1.21x | 0.0 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1597.22 | 71.662 | 71.482 | +2.36% | +0.06% | 0.99x | 0.1 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.983e-06 | 71.247 | 53.086 | +1.87% | +0.63% | 3.44x | 2.5 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5976 | 70.294 | 71.324 | +2.45% | +0.23% | 0.78x | 1.7 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | JTO/USD | 0.18144 | 64.398 | 67.180 | +9.62% | +0.91% | 0.27x | 18.2 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.1206 | 60.870 | 53.609 | +0.62% | +0.12% | 1.67x | 2.7 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 62.07 | 60.498 | 64.261 | +1.44% | +0.08% | 0.58x | 1.6 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MON/USD | 0.00944 | 59.392 | 62.651 | +5.36% | -1.67% | 1.51x | 21.2 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.08413 | 51.329 | 50.311 | +1.98% | -0.21% | 1.21x | 1.2 | 2026-12-25T10:17:00.628793+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.665 | 0.03866 | -0.10% | 0.45x |
| 2 | XBT/USD | 71.560 | 50347.2 | +0.05% | 1.21x |
| 3 | ETH/USD | 71.482 | 1597.22 | +0.06% | 0.99x |
| 4 | SUI/USD | 71.324 | 0.5976 | +0.23% | 0.78x |
| 5 | BAT/USD | 69.155 | 0.06805 | -0.04% | 4.64x |
| 6 | JTO/USD | 67.180 | 0.18144 | +0.91% | 0.27x |
| 7 | XRP/USD | 66.634 | 0.82398 | +0.32% | 1.85x |
| 8 | SOL/USD | 64.261 | 62.07 | +0.08% | 0.58x |
| 9 | MON/USD | 62.651 | 0.00944 | -1.67% | 1.51x |
| 10 | XLM/USD | 53.609 | 0.1206 | +0.12% | 1.67x |
| 11 | PEPE/USD | 53.086 | 3.983e-06 | +0.63% | 3.44x |
| 12 | CC/USD | 50.311 | 0.08413 | -0.21% | 1.21x |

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

- Persisted scans: 5367; predictions: 52102; observations: 3241111.
- Matured sampled outcomes across 1/6/24/48h: 155015; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51768176677 · **Generation:** 5367 · **Legacy run:** 51768176677
**Main quote time:** 2026-12-25T10:17:08.801553+00:00 · **Legacy report time:** 2026-12-25T10:17:34.293854+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03866 | 84.60 | -0.10% | 0.45x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | BAT/USD | 0.06805 | 83.93 | -0.04% | 4.64x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 3 | XRP/USD ⭐ | 0.82398 | 76.76 | +0.32% | 1.85x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD | 50347.2 | 73.86 | +0.05% | 1.21x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1597.22 | 71.66 | +0.06% | 0.99x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 6 | PEPE/USD | 3.983e-06 | 71.25 | +0.63% | 3.44x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5976 | 70.29 | +0.23% | 0.78x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | JTO/USD | 0.18144 | 64.40 | +0.91% | 0.27x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 9 | XLM/USD | 0.1206 | 60.87 | +0.12% | 1.67x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 62.07 | 60.50 | +0.08% | 0.58x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | MON/USD | 0.00944 | 59.39 | -1.67% | 1.51x | WEAK 40/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | CC/USD | 0.08413 | 51.33 | -0.21% | 1.21x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.82458 | 77.06 | +0.32% | 1.85x | 51955 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0507982 | 65.70 | +0.06% | 1.44x | 18927 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
