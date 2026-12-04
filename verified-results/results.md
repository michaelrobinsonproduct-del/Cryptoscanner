# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T13:49:49.767514+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47346741429
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2b8687795106deb21ce7c600f3c83a8b592f0500 (atomic ledger/results publication)
**Ledger generation:** 3005 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10136 | 83.231 | 94.574 | +7.86% | -0.91% | 0.32x | 10.9 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.6955 | 76.574 | 57.365 | +5.12% | +0.84% | 3.21x | 23.7 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 22.939 | 74.777 | 59.006 | +1.20% | +1.09% | 2.03x | 8.7 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | BASED/USD | 0.04385 | 68.162 | 59.717 | +7.06% | +1.48% | 1.10x | 32.2 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | PUMP/USD | 0.002633 | 64.859 | 47.190 | +1.43% | +0.53% | 3.19x | 15.2 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRX/USD | 0.284643 | 60.660 | 51.263 | +0.82% | +0.05% | 1.91x | 1.3 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SPX/USD | 0.2672 | 48.591 | 28.678 | +0.45% | +0.98% | 5.18x | 15.0 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 8 | STRK/USD | 0.03499 | 44.547 | 57.287 | +2.37% | -1.05% | 0.25x | 28.6 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | WEAK 17/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | MEGA/USD | 0.03789 | 37.253 | 39.283 | +2.88% | +0.16% | 0.72x | 23.8 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | DCR/USD | 9.877 | 35.410 | 36.167 | +0.77% | +0.09% | 0.88x | 1.0 | 2026-12-04T13:49:43.225061+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.574 | 0.10136 | -0.91% | 0.32x |
| 2 | BASED/USD | 59.717 | 0.04385 | +1.48% | 1.10x |
| 3 | VVV/USD | 59.006 | 22.939 | +1.09% | 2.03x |
| 4 | PIEVERSE/USD | 57.365 | 2.6955 | +0.84% | 3.21x |
| 5 | STRK/USD | 57.287 | 0.03499 | -1.05% | 0.25x |
| 6 | TRX/USD | 51.263 | 0.284643 | +0.05% | 1.91x |
| 7 | PUMP/USD | 47.190 | 0.002633 | +0.53% | 3.19x |
| 8 | MEGA/USD | 39.283 | 0.03789 | +0.16% | 0.72x |
| 9 | DCR/USD | 36.167 | 9.877 | +0.09% | 0.88x |
| 10 | SPX/USD | 28.678 | 0.2672 | +0.98% | 5.18x |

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

- Persisted scans: 3005; predictions: 27395; observations: 1822807.
- Matured sampled outcomes across 1/6/24/48h: 75328; gap abstentions: 29982. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47346741429 · **Generation:** 3005 · **Legacy run:** 47346741429
**Main quote time:** 2026-12-04T13:49:49.767514+00:00 · **Legacy report time:** 2026-12-04T13:50:21.339583+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10136 | 83.23 | -0.91% | 0.32x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.6955 | 76.57 | +0.84% | 3.21x | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD | 22.939 | 74.78 | +1.09% | 2.03x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | BASED/USD | 0.04385 | 68.16 | +1.48% | 1.10x | MODERATE 59/100 | EXTREME 86/100 | Do nothing |
| 5 | PUMP/USD | 0.002633 | 64.86 | +0.53% | 3.19x | STRONG 82/100 | HIGH 61/100 | Watch |
| 6 | TRX/USD | 0.284643 | 60.66 | +0.05% | 1.91x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 7 | SPX/USD | 0.2672 | 48.59 | +0.98% | 5.18x | STRONG 74/100 | HIGH 66/100 | Watch |
| 8 | STRK/USD | 0.03499 | 44.55 | -1.05% | 0.25x | WEAK 17/100 | EXTREME 92/100 | Do nothing |
| 9 | MEGA/USD | 0.03789 | 37.25 | +0.16% | 0.72x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 10 | DCR/USD | 9.877 | 35.41 | +0.09% | 0.88x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.6955 | 77.39 | +0.36% | 4.17x | 2197 | STRONG 99/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
