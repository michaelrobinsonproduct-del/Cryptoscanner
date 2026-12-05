# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T03:35:03.008220+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47473537882
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6d20075986fc1fb7cfe148c4938d91b13baec33e (atomic ledger/results publication)
**Ledger generation:** 3077 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.0707 | 76.634 | 49.362 | +3.30% | +3.57% | 1.94x | 27.0 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | VELO/USD | 0.00199 | 73.501 | 68.534 | +6.42% | +0.91% | 1.04x | 15.1 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | LTC/USD | 34.14 | 69.731 | 63.939 | +1.49% | +0.79% | 1.18x | 2.9 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002254 | 69.442 | 62.262 | +2.36% | +1.44% | 1.00x | 8.9 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.0857 | 68.756 | 49.069 | +0.82% | +2.25% | 1.84x | 23.4 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XLM/USD | 0.104335 | 64.905 | 55.501 | +0.57% | +1.36% | 1.26x | 7.0 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 3.7653 | 60.664 | 62.044 | +1.25% | +1.45% | 0.13x | 3.5 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STABLE/USD | 0.02097 | 58.120 | 58.156 | +6.83% | -3.01% | 3.31x | 38.3 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.087354 | 56.239 | 37.595 | +1.16% | +0.73% | 3.17x | 6.1 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 10 | PAXG/USD | 3759.75 | 48.103 | 56.497 | +0.28% | +0.06% | 0.13x | 0.9 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | W/USD | 0.006991 | 44.149 | 42.946 | +2.03% | +0.45% | 0.90x | 10.0 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | OP/USD | 0.06262 | 42.612 | 40.404 | +1.26% | +1.34% | 0.55x | 8.0 | 2026-12-05T03:34:56.105103+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VELO/USD | 68.534 | 0.00199 | +0.91% | 1.04x |
| 2 | LTC/USD | 63.939 | 34.14 | +0.79% | 1.18x |
| 3 | PUMP/USD | 62.262 | 0.002254 | +1.44% | 1.00x |
| 4 | UNI/USD | 62.044 | 3.7653 | +1.45% | 0.13x |
| 5 | STABLE/USD | 58.156 | 0.02097 | -3.01% | 3.31x |
| 6 | PAXG/USD | 56.497 | 3759.75 | +0.06% | 0.13x |
| 7 | XLM/USD | 55.501 | 0.104335 | +1.36% | 1.26x |
| 8 | USELESS/USD | 49.362 | 0.0707 | +3.57% | 1.94x |
| 9 | ENA/USD | 49.069 | 0.0857 | +2.25% | 1.84x |
| 10 | W/USD | 42.946 | 0.006991 | +0.45% | 0.90x |
| 11 | OP/USD | 40.404 | 0.06262 | +1.34% | 0.55x |
| 12 | CAP/USD | 37.595 | 0.087354 | +0.73% | 3.17x |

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

- Persisted scans: 3077; predictions: 27923; observations: 1866121.
- Matured sampled outcomes across 1/6/24/48h: 77302; gap abstentions: 30881. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47473537882 · **Generation:** 3077 · **Legacy run:** 47473537882
**Main quote time:** 2026-12-05T03:35:03.008220+00:00 · **Legacy report time:** 2026-12-05T03:35:30.257658+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0707 | 76.63 | +3.57% | 1.94x | STRONG 83/100 | VERY_HIGH 77/100 | Watch |
| 2 | VELO/USD ⭐ | 0.00199 | 73.50 | +0.91% | 1.04x | STRONG 77/100 | VERY_HIGH 80/100 | Watch |
| 3 | LTC/USD | 34.14 | 69.73 | +0.79% | 1.18x | STRONG 70/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD | 0.002254 | 69.44 | +1.44% | 1.00x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD | 0.0857 | 68.76 | +2.25% | 1.84x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 6 | XLM/USD | 0.104335 | 64.91 | +1.36% | 1.26x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD | 3.7653 | 60.66 | +1.45% | 0.13x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | STABLE/USD | 0.02097 | 58.12 | -3.01% | 3.31x | WEAK 44/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | CAP/USD | 0.087354 | 56.24 | +0.73% | 3.17x | STRONG 83/100 | HIGH 60/100 | Watch |
| 10 | PAXG/USD | 3759.75 | 48.10 | +0.06% | 0.13x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | W/USD | 0.006991 | 44.15 | +0.45% | 0.90x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 12 | OP/USD | 0.06262 | 42.61 | +1.34% | 0.55x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03634 | 91.13 | +1.60% | 1.33x | 17475 | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD | 0.7172 | 80.19 | +0.29% | 1.76x | 7952 | STRONG 75/100 | HIGH 67/100 | Consider small entry |
| 3 | VELO/USD ⭐ | 0.00199 | 76.84 | +1.58% | 1.35x | 2674 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.07042 | 69.92 | +1.95% | 1.38x | 5979 | STRONG 80/100 | HIGH 67/100 | Watch |

**Same-run overlap:** USELESS/USD, VELO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
