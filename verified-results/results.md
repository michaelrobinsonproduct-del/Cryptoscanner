# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T23:12:50.576615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52405614261
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 62145ac25f49c30560d58040da31a62884e1b352 (atomic ledger/results publication)
**Ledger generation:** 5723 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.398 | 80.300 | 62.279 | +5.03% | +0.60% | 3.26x | 10.8 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | STRONG 90/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | JTO/USD | 0.1667 | 58.950 | 45.688 | +3.06% | -0.35% | 3.17x | 13.2 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ZEC/USD | 807.27 | 58.504 | 64.121 | +1.53% | +0.19% | 0.34x | 3.2 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10628 | 57.737 | 64.452 | +3.98% | +0.07% | 0.30x | 9.4 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003448 | 56.691 | 66.896 | +3.05% | -0.43% | 0.20x | 5.8 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | MON/USD | 0.00917 | 56.670 | 64.600 | +4.44% | +0.11% | 0.15x | 10.9 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04012 | 56.203 | 58.703 | +2.40% | +0.22% | 0.64x | 2.5 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | FARTCOIN/USD | 0.06755 | 54.439 | 49.247 | +2.96% | -0.07% | 1.56x | 14.8 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7591 | 46.478 | 56.473 | +3.72% | -0.46% | 0.23x | 4.0 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.71663 | 41.076 | 43.394 | +0.52% | -0.22% | 0.88x | 7.5 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.3616 | 40.327 | 43.694 | +1.30% | +0.14% | 0.59x | 2.9 | 2026-12-28T23:12:46.027136+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 66.896 | 0.003448 | -0.43% | 0.20x |
| 2 | MON/USD | 64.600 | 0.00917 | +0.11% | 0.15x |
| 3 | ALGO/USD | 64.452 | 0.10628 | +0.07% | 0.30x |
| 4 | ZEC/USD | 64.121 | 807.27 | +0.19% | 0.34x |
| 5 | RIVER/USD | 62.279 | 1.398 | +0.60% | 3.26x |
| 6 | NIGHT/USD | 58.703 | 0.04012 | +0.22% | 0.64x |
| 7 | TRUMP/USD | 56.473 | 0.7591 | -0.46% | 0.23x |
| 8 | FARTCOIN/USD | 49.247 | 0.06755 | -0.07% | 1.56x |
| 9 | JTO/USD | 45.688 | 0.1667 | -0.35% | 3.17x |
| 10 | PEARL/USD | 43.694 | 1.3616 | +0.14% | 0.59x |
| 11 | DGAI/USD | 43.394 | 0.71663 | -0.22% | 0.88x |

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

- Persisted scans: 5723; predictions: 54849; observations: 3456040.
- Matured sampled outcomes across 1/6/24/48h: 167420; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52405614261 · **Generation:** 5723 · **Legacy run:** 52405614261
**Main quote time:** 2026-12-28T23:12:50.576615+00:00 · **Legacy report time:** 2026-12-28T23:13:27.684086+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.398 | 80.30 | +0.60% | 3.26x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | JTO/USD | 0.1667 | 58.95 | -0.35% | 3.17x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD | 807.27 | 58.50 | +0.19% | 0.34x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 4 | ALGO/USD | 0.10628 | 57.74 | +0.07% | 0.30x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | PUMP/USD | 0.003448 | 56.69 | -0.43% | 0.20x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | MON/USD | 0.00917 | 56.67 | +0.11% | 0.15x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | NIGHT/USD | 0.04012 | 56.20 | +0.22% | 0.64x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | FARTCOIN/USD | 0.06755 | 54.44 | -0.07% | 1.56x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |
| 9 | TRUMP/USD | 0.7591 | 46.48 | -0.46% | 0.23x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | DGAI/USD | 0.71663 | 41.08 | -0.22% | 0.88x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 11 | PEARL/USD | 1.3616 | 40.33 | +0.14% | 0.59x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.398 | 81.26 | +0.60% | 3.26x | 3141 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | TRUST/USD | 0.09497 | 77.57 | +0.45% | 1.94x | 4650 | STRONG 79/100 | HIGH 66/100 | Consider small entry |
| 3 | XCN/USD | 0.002768 | 77.39 | +0.84% | 1.80x | 2723 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
