# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:20:09.868086+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47351842586
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 997bd90e663f4f3780d51905cca342a8827ab6ec (atomic ledger/results publication)
**Ledger generation:** 3008 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10107 | 103.382 | 92.075 | +7.56% | +0.86% | 1.70x | 15.8 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.03588 | 75.967 | 75.861 | +4.97% | -0.14% | 1.08x | 27.9 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 2.6984 | 48.361 | 51.051 | +5.24% | +0.84% | 0.31x | 37.9 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | DCR/USD | 9.849 | 45.674 | 34.142 | +0.48% | -0.03% | 2.17x | 1.0 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TRX/USD | 0.283054 | 44.999 | 47.334 | +0.25% | -0.56% | 1.04x | 1.8 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | VVV/USD | 22.791 | 43.596 | 44.931 | +0.54% | -0.20% | 0.96x | 27.7 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | ZEREBRO/USD | 0.02063 | 14.533 | 21.422 | +0.39% | -0.58% | 0.60x | 24.3 | 2026-12-04T14:20:03.442547+00:00 | Not calibrated | WEAK 2/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.075 | 0.10107 | +0.86% | 1.70x |
| 2 | STRK/USD | 75.861 | 0.03588 | -0.14% | 1.08x |
| 3 | PIEVERSE/USD | 51.051 | 2.6984 | +0.84% | 0.31x |
| 4 | TRX/USD | 47.334 | 0.283054 | -0.56% | 1.04x |
| 5 | VVV/USD | 44.931 | 22.791 | -0.20% | 0.96x |
| 6 | DCR/USD | 34.142 | 9.849 | -0.03% | 2.17x |
| 7 | ZEREBRO/USD | 21.422 | 0.02063 | -0.58% | 0.60x |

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

- Persisted scans: 3008; predictions: 27417; observations: 1824591.
- Matured sampled outcomes across 1/6/24/48h: 75386; gap abstentions: 30018. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47351842586 · **Generation:** 3008 · **Legacy run:** 47351842586
**Main quote time:** 2026-12-04T14:20:09.868086+00:00 · **Legacy report time:** 2026-12-04T14:20:38.647989+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10107 | 103.38 | +0.86% | 1.70x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD | 0.03588 | 75.97 | -0.14% | 1.08x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 3 | PIEVERSE/USD | 2.6984 | 48.36 | +0.84% | 0.31x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 4 | DCR/USD | 9.849 | 45.67 | -0.03% | 2.17x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 5 | TRX/USD | 0.283054 | 45.00 | -0.56% | 1.04x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | VVV/USD | 22.791 | 43.60 | -0.20% | 0.96x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | ZEREBRO/USD | 0.02063 | 14.53 | -0.58% | 0.60x | WEAK 2/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10117 | 90.38 | +0.86% | 1.70x | 38598 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
