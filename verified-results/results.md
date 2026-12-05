# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T22:45:40.101154+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47578125554
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 468aa1b1705fb26fec87aa70f1b57d605b4f6c4f (atomic ledger/results publication)
**Ledger generation:** 3173 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.1141 | 111.711 | 97.150 | +9.98% | +0.79% | 2.06x | 5.7 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 2.971e-06 | 91.079 | 94.946 | +6.83% | -1.10% | 1.16x | 10.1 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | VVV/USD | 23.461 | 84.396 | 94.669 | +8.52% | -0.87% | 0.41x | 10.7 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | CC/USD | 0.06833 | 78.919 | 88.013 | +5.86% | -0.41% | 0.29x | 5.9 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.0957 | 75.797 | 65.009 | +11.75% | -0.84% | 3.88x | 24.9 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0887 | 72.100 | 79.814 | +4.35% | -0.34% | 0.40x | 11.3 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04382 | 67.822 | 77.616 | +9.55% | -0.86% | 0.45x | 4.6 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7449 | 67.027 | 79.095 | +8.08% | -0.95% | 0.27x | 2.7 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5593 | 51.443 | 58.887 | +0.81% | -0.87% | 0.69x | 3.6 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TAO/USD | 144.2502 | 50.806 | 56.041 | +0.67% | -0.71% | 0.83x | 7.4 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | UNI/USD | 3.7426 | 49.731 | 57.226 | +0.64% | -1.06% | 0.78x | 4.5 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | WIF/USD | 0.119 | 43.795 | 53.864 | +3.39% | -0.42% | 0.20x | 8.4 | 2026-12-05T22:45:31.931690+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 97.150 | 0.1141 | +0.79% | 2.06x |
| 2 | PEPE/USD | 94.946 | 2.971e-06 | -1.10% | 1.16x |
| 3 | VVV/USD | 94.669 | 23.461 | -0.87% | 0.41x |
| 4 | CC/USD | 88.013 | 0.06833 | -0.41% | 0.29x |
| 5 | ENA/USD | 79.814 | 0.0887 | -0.34% | 0.40x |
| 6 | TRUMP/USD | 79.095 | 0.7449 | -0.95% | 0.27x |
| 7 | SKY/USD | 77.616 | 0.04382 | -0.86% | 0.45x |
| 8 | PIEVERSE/USD | 65.009 | 3.0957 | -0.84% | 3.88x |
| 9 | SUI/USD | 58.887 | 0.5593 | -0.87% | 0.69x |
| 10 | UNI/USD | 57.226 | 3.7426 | -1.06% | 0.78x |
| 11 | TAO/USD | 56.041 | 144.2502 | -0.71% | 0.83x |
| 12 | WIF/USD | 53.864 | 0.119 | -0.42% | 0.20x |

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

- Persisted scans: 3173; predictions: 29038; observations: 1924357.
- Matured sampled outcomes across 1/6/24/48h: 80894; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 435 (sampled only; not a success-rate estimate).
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

**Writer:** 47578125554 · **Generation:** 3173 · **Legacy run:** 47578125554
**Main quote time:** 2026-12-05T22:45:40.101154+00:00 · **Legacy report time:** 2026-12-05T22:46:09.938020+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.1141 | 111.71 | +0.79% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 2.971e-06 | 91.08 | -1.10% | 1.16x | MODERATE 51/100 | VERY_HIGH 78/100 | Watch |
| 3 | VVV/USD | 23.461 | 84.40 | -0.87% | 0.41x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 4 | CC/USD | 0.06833 | 78.92 | -0.41% | 0.29x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | PIEVERSE/USD | 3.0957 | 75.80 | -0.84% | 3.88x | MODERATE 58/100 | VERY_HIGH 78/100 | Watch |
| 6 | ENA/USD | 0.0887 | 72.10 | -0.34% | 0.40x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 7 | SKY/USD | 0.04382 | 67.82 | -0.86% | 0.45x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 8 | TRUMP/USD | 0.7449 | 67.03 | -0.95% | 0.27x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 9 | SUI/USD | 0.5593 | 51.44 | -0.87% | 0.69x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TAO/USD | 144.2502 | 50.81 | -0.71% | 0.83x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | UNI/USD | 3.7426 | 49.73 | -1.06% | 0.78x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | WIF/USD | 0.119 | 43.79 | -0.42% | 0.20x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.11439 | 94.73 | +0.79% | 2.06x | 30649 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD | 0.003559 | 73.71 | +0.56% | 1.19x | 2916 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
