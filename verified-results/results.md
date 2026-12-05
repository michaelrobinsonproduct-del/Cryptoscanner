# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T03:55:24.190658+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47475355964
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 665115c4245cf17e027a281c1b50cfc67cbf867d (atomic ledger/results publication)
**Ledger generation:** 3079 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STABLE/USD | 0.0211 | 63.643 | 63.116 | +7.49% | +0.38% | 0.86x | 28.4 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | XMR/USD | 282.4 | 63.417 | 53.348 | +0.55% | -0.44% | 2.23x | 11.0 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 3 | W/USD | 0.007009 | 58.551 | 45.751 | +2.29% | -0.44% | 8.72x | 8.6 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CRV/USD | 0.13112 | 57.546 | 52.291 | +1.71% | +1.10% | 0.98x | 12.2 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LTC/USD | 33.95 | 55.885 | 58.504 | +0.92% | -0.29% | 0.88x | 5.9 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.104258 | 55.220 | 56.132 | +0.50% | -0.05% | 0.93x | 4.7 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.087913 | 49.235 | 42.099 | +1.80% | +0.72% | 1.35x | 6.1 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002248 | 49.148 | 60.337 | +2.09% | -0.31% | 0.04x | 8.9 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | USELESS/USD | 0.07046 | 47.743 | 51.879 | +2.95% | -0.69% | 0.93x | 17.0 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.7521 | 47.496 | 57.159 | +0.90% | -0.34% | 0.20x | 8.3 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | FIL/USD | 0.4001 | 43.030 | 44.998 | +0.78% | +0.10% | 0.75x | 7.5 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ASTER/USD | 0.34193 | 37.915 | 35.684 | +0.43% | +0.64% | 0.90x | 11.4 | 2026-12-05T03:55:15.555267+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STABLE/USD | 63.116 | 0.0211 | +0.38% | 0.86x |
| 2 | PUMP/USD | 60.337 | 0.002248 | -0.31% | 0.04x |
| 3 | LTC/USD | 58.504 | 33.95 | -0.29% | 0.88x |
| 4 | UNI/USD | 57.159 | 3.7521 | -0.34% | 0.20x |
| 5 | XLM/USD | 56.132 | 0.104258 | -0.05% | 0.93x |
| 6 | XMR/USD | 53.348 | 282.4 | -0.44% | 2.23x |
| 7 | CRV/USD | 52.291 | 0.13112 | +1.10% | 0.98x |
| 8 | USELESS/USD | 51.879 | 0.07046 | -0.69% | 0.93x |
| 9 | W/USD | 45.751 | 0.007009 | -0.44% | 8.72x |
| 10 | FIL/USD | 44.998 | 0.4001 | +0.10% | 0.75x |
| 11 | CAP/USD | 42.099 | 0.087913 | +0.72% | 1.35x |
| 12 | ASTER/USD | 35.684 | 0.34193 | +0.64% | 0.90x |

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

- Persisted scans: 3079; predictions: 27947; observations: 1867331.
- Matured sampled outcomes across 1/6/24/48h: 77338; gap abstentions: 30893. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47475355964 · **Generation:** 3079 · **Legacy run:** 47475355964
**Main quote time:** 2026-12-05T03:55:24.190658+00:00 · **Legacy report time:** 2026-12-05T03:55:52.439080+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD | 0.0211 | 63.64 | +0.38% | 0.86x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 2 | XMR/USD | 282.4 | 63.42 | -0.44% | 2.23x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 3 | W/USD | 0.007009 | 58.55 | -0.44% | 8.72x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 4 | CRV/USD | 0.13112 | 57.55 | +1.10% | 0.98x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | LTC/USD | 33.95 | 55.88 | -0.29% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | XLM/USD | 0.104258 | 55.22 | -0.05% | 0.93x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | CAP/USD | 0.087913 | 49.24 | +0.72% | 1.35x | STRONG 70/100 | HIGH 60/100 | Watch |
| 8 | PUMP/USD | 0.002248 | 49.15 | -0.31% | 0.04x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | USELESS/USD | 0.07046 | 47.74 | -0.69% | 0.93x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | UNI/USD | 3.7521 | 47.50 | -0.34% | 0.20x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | FIL/USD | 0.4001 | 43.03 | +0.10% | 0.75x | WEAK 42/100 | HIGH 62/100 | Watch |
| 12 | ASTER/USD | 0.34193 | 37.91 | +0.64% | 0.90x | WEAK 44/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00789 | 78.51 | +2.33% | 2.61x | 8315 | STRONG 84/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
