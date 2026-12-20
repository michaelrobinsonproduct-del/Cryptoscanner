# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T22:52:04.307513+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50690320087
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a909102c32521ef4d8462d87e45a6a19ca984e3 (atomic ledger/results publication)
**Ledger generation:** 4825 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.111 | 97.278 | 95.497 | +8.87% | -0.49% | 1.42x | 9.0 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PROS/USD | 0.6639 | 73.130 | 73.294 | +10.58% | +0.42% | 0.77x | 9.0 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0408 | 72.724 | 73.885 | +4.59% | +0.20% | 0.79x | 2.5 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | APR/USD | 0.02268 | 66.403 | 71.839 | +7.34% | +0.04% | 0.43x | 8.8 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.8119 | 65.917 | 69.895 | +6.02% | -0.56% | 0.88x | 12.6 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10649 | 64.534 | 63.766 | +1.92% | +1.12% | 0.52x | 9.4 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XMR/USD | 382.93 | 52.875 | 55.846 | +0.68% | -0.05% | 0.73x | 7.8 | 2026-12-20T22:52:00.298274+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.497 | 31.111 | -0.49% | 1.42x |
| 2 | NIGHT/USD | 73.885 | 0.0408 | +0.20% | 0.79x |
| 3 | PROS/USD | 73.294 | 0.6639 | +0.42% | 0.77x |
| 4 | APR/USD | 71.839 | 0.02268 | +0.04% | 0.43x |
| 5 | PIEVERSE/USD | 69.895 | 3.8119 | -0.56% | 0.88x |
| 6 | ALGO/USD | 63.766 | 0.10649 | +1.12% | 0.52x |
| 7 | XMR/USD | 55.846 | 382.93 | -0.05% | 0.73x |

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

- Persisted scans: 4825; predictions: 47474; observations: 2915423.
- Matured sampled outcomes across 1/6/24/48h: 140315; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50690320087 · **Generation:** 4825 · **Legacy run:** 50690320087
**Main quote time:** 2026-12-20T22:52:04.307513+00:00 · **Legacy report time:** 2026-12-20T22:52:40.336656+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.111 | 97.28 | -0.49% | 1.42x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | PROS/USD | 0.6639 | 73.13 | +0.42% | 0.77x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | NIGHT/USD | 0.0408 | 72.72 | +0.20% | 0.79x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | APR/USD | 0.02268 | 66.40 | +0.04% | 0.43x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 5 | PIEVERSE/USD | 3.8119 | 65.92 | -0.56% | 0.88x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | ALGO/USD | 0.10649 | 64.53 | +1.12% | 0.52x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | XMR/USD | 382.93 | 52.88 | -0.05% | 0.73x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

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
