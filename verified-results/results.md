# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T19:27:05.593361+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51835457193
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5d850f5414c72809a42491ff7eba0e6da4847b3c (atomic ledger/results publication)
**Ledger generation:** 5404 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.104924 | 83.251 | 79.792 | +9.47% | -0.21% | 1.45x | 6.1 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.71215 | 81.115 | 80.496 | +8.19% | +0.24% | 0.94x | 16.7 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 398.63 | 77.503 | 76.975 | +3.77% | -0.15% | 1.13x | 8.8 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 49378.1 | 68.685 | 57.767 | +0.40% | -0.01% | 2.10x | 0.0 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.306 | 65.363 | 40.321 | +2.03% | +2.01% | 2.52x | 11.5 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.0378 | 63.450 | 65.548 | +4.10% | +0.16% | 0.71x | 2.6 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.08609 | 63.268 | 68.717 | +4.35% | -0.38% | 0.65x | 1.2 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.12438 | 61.559 | 53.743 | +4.89% | -1.44% | 2.72x | 27.5 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1574.5 | 57.475 | 61.289 | +0.90% | +0.00% | 0.62x | 0.1 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81434 | 55.013 | 58.062 | +0.48% | -0.06% | 0.72x | 0.6 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4612 | 40.616 | 40.220 | +1.09% | +0.25% | 0.92x | 6.9 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 12 | ANTS/USD | 0.5054 | 33.919 | 43.659 | +1.75% | -0.20% | 0.12x | 7.9 | 2026-12-25T19:26:57.038662+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 80.496 | 0.71215 | +0.24% | 0.94x |
| 2 | CAP/USD | 79.792 | 0.104924 | -0.21% | 1.45x |
| 3 | XMR/USD | 76.975 | 398.63 | -0.15% | 1.13x |
| 4 | CC/USD | 68.717 | 0.08609 | -0.38% | 0.65x |
| 5 | NIGHT/USD | 65.548 | 0.0378 | +0.16% | 0.71x |
| 6 | ETH/USD | 61.289 | 1574.5 | +0.00% | 0.62x |
| 7 | XRP/USD | 58.062 | 0.81434 | -0.06% | 0.72x |
| 8 | XBT/USD | 57.767 | 49378.1 | -0.01% | 2.10x |
| 9 | USELESS/USD | 53.743 | 0.12438 | -1.44% | 2.72x |
| 10 | ANTS/USD | 43.659 | 0.5054 | -0.20% | 0.12x |
| 11 | RIVER/USD | 40.321 | 1.306 | +2.01% | 2.52x |
| 12 | PEARL/USD | 40.220 | 1.4612 | +0.25% | 0.92x |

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

- Persisted scans: 5404; predictions: 52524; observations: 3263422.
- Matured sampled outcomes across 1/6/24/48h: 156697; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51835457193 · **Generation:** 5404 · **Legacy run:** 51835457193
**Main quote time:** 2026-12-25T19:27:05.593361+00:00 · **Legacy report time:** 2026-12-25T19:27:29.609645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.104924 | 83.25 | -0.21% | 1.45x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.71215 | 81.11 | +0.24% | 0.94x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD | 398.63 | 77.50 | -0.15% | 1.13x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 49378.1 | 68.69 | -0.01% | 2.10x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | RIVER/USD | 1.306 | 65.36 | +2.01% | 2.52x | STRONG 83/100 | HIGH 66/100 | Watch |
| 6 | NIGHT/USD | 0.0378 | 63.45 | +0.16% | 0.71x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.08609 | 63.27 | -0.38% | 0.65x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | USELESS/USD | 0.12438 | 61.56 | -1.44% | 2.72x | MODERATE 51/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | ETH/USD | 1574.5 | 57.48 | +0.00% | 0.62x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.81434 | 55.01 | -0.06% | 0.72x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEARL/USD | 1.4612 | 40.62 | +0.25% | 0.92x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 12 | ANTS/USD | 0.5054 | 33.92 | -0.20% | 0.12x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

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
