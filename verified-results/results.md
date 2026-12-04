# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T12:55:00.574959+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47337847068
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 47bed749fb43383286b77d3fa92fa2cea00ca390 (atomic ledger/results publication)
**Ledger generation:** 3000 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0348 | 79.392 | 51.870 | +1.81% | +2.50% | 3.07x | 31.7 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002618 | 62.490 | 46.536 | +0.85% | +0.19% | 6.91x | 11.5 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DCR/USD | 9.864 | 49.977 | 35.230 | +0.63% | -0.05% | 7.93x | 1.0 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ASTER/USD | 0.40327 | 48.456 | 36.536 | +0.36% | -0.62% | 3.69x | 10.2 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XPL/USD | 0.04607 | 46.944 | 34.532 | +0.79% | -0.52% | 9.91x | 8.7 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 6 | TRX/USD | 0.283201 | 41.489 | 47.709 | +0.31% | +0.21% | 0.27x | 1.1 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FET/USD | 0.1184 | 32.213 | 32.010 | +0.51% | -0.42% | 1.23x | 17.0 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | MEGA/USD | 0.03765 | 31.515 | 37.468 | +2.23% | -0.26% | 0.54x | 18.6 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | WEAK 16/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.8229 | 29.912 | 30.397 | +0.54% | -0.25% | 1.08x | 30.4 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | ZEREBRO/USD | 0.02064 | 24.206 | 26.609 | +0.44% | +0.44% | 0.54x | 14.5 | 2026-12-04T12:54:52.139027+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 51.870 | 0.0348 | +2.50% | 3.07x |
| 2 | TRX/USD | 47.709 | 0.283201 | +0.21% | 0.27x |
| 3 | PUMP/USD | 46.536 | 0.002618 | +0.19% | 6.91x |
| 4 | MEGA/USD | 37.468 | 0.03765 | -0.26% | 0.54x |
| 5 | ASTER/USD | 36.536 | 0.40327 | -0.62% | 3.69x |
| 6 | DCR/USD | 35.230 | 9.864 | -0.05% | 7.93x |
| 7 | XPL/USD | 34.532 | 0.04607 | -0.52% | 9.91x |
| 8 | FET/USD | 32.010 | 0.1184 | -0.42% | 1.23x |
| 9 | TRUMP/USD | 30.397 | 0.8229 | -0.25% | 1.08x |
| 10 | ZEREBRO/USD | 26.609 | 0.02064 | +0.44% | 0.54x |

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

- Persisted scans: 3000; predictions: 27351; observations: 1819837.
- Matured sampled outcomes across 1/6/24/48h: 75225; gap abstentions: 29910. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47337847068 · **Generation:** 3000 · **Legacy run:** 47337847068
**Main quote time:** 2026-12-04T12:55:00.574959+00:00 · **Legacy report time:** 2026-12-04T12:56:12.741659+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0348 | 79.39 | +2.50% | 3.07x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | PUMP/USD | 0.002618 | 62.49 | +0.19% | 6.91x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | DCR/USD | 9.864 | 49.98 | -0.05% | 7.93x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 4 | ASTER/USD | 0.40327 | 48.46 | -0.62% | 3.69x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 5 | XPL/USD | 0.04607 | 46.94 | -0.52% | 9.91x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 6 | TRX/USD | 0.283201 | 41.49 | +0.21% | 0.27x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | FET/USD | 0.1184 | 32.21 | -0.42% | 1.23x | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | MEGA/USD | 0.03765 | 31.52 | -0.26% | 0.54x | WEAK 16/100 | EXTREME 94/100 | Do nothing |
| 9 | TRUMP/USD | 0.8229 | 29.91 | -0.25% | 1.08x | WEAK 15/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | ZEREBRO/USD | 0.02064 | 24.21 | +0.44% | 0.54x | WEAK 37/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03471 | 67.18 | +1.19% | 3.97x | 25961 | STRONG 84/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
