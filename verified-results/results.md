# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T18:34:47.032837+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49872428606
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d15781c0fb2f71ff4e74cb073104803077077d0 (atomic ledger/results publication)
**Ledger generation:** 4409 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.1962 | 83.860 | 65.311 | +5.37% | +0.71% | 2.87x | 10.2 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | STRONG 92/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 145.856 | 64.332 | 59.478 | +1.00% | -0.62% | 1.80x | 5.1 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024002 | 63.762 | 66.412 | +5.84% | +0.13% | 0.67x | 10.8 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | BASED/USD | 0.05212 | 59.678 | 66.167 | +5.44% | -0.06% | 0.38x | 15.4 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | PEPE/USD | 3.529e-06 | 53.382 | 56.746 | +2.08% | -0.93% | 1.13x | 5.7 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.5795 | 51.980 | 54.681 | +4.14% | -0.15% | 0.80x | 14.2 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7704 | 51.934 | 39.067 | +1.64% | -0.43% | 3.62x | 15.6 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | FIL/USD | 0.3801 | 51.645 | 37.300 | +1.33% | -0.13% | 2.62x | 7.9 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0969 | 45.533 | 42.453 | +0.52% | -0.31% | 1.46x | 10.3 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ZRO/USD | 0.62 | 43.289 | 46.753 | +2.82% | +0.65% | 0.33x | 16.2 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | XDC/USD | 0.02356 | 23.476 | 26.768 | +0.55% | -0.38% | 0.86x | 17.0 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | WEAK 12/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | WLFI/USD | 0.00615 | 18.398 | 18.543 | +0.49% | -0.33% | 1.15x | 32.5 | 2026-12-16T18:34:40.999668+00:00 | Not calibrated | WEAK 9/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 66.412 | 0.024002 | +0.13% | 0.67x |
| 2 | BASED/USD | 66.167 | 0.05212 | -0.06% | 0.38x |
| 3 | WLD/USD | 65.311 | 0.1962 | +0.71% | 2.87x |
| 4 | TAO/USD | 59.478 | 145.856 | -0.62% | 1.80x |
| 5 | PEPE/USD | 56.746 | 3.529e-06 | -0.93% | 1.13x |
| 6 | PIEVERSE/USD | 54.681 | 4.5795 | -0.15% | 0.80x |
| 7 | ZRO/USD | 46.753 | 0.62 | +0.65% | 0.33x |
| 8 | ENA/USD | 42.453 | 0.0969 | -0.31% | 1.46x |
| 9 | TRUMP/USD | 39.067 | 0.7704 | -0.43% | 3.62x |
| 10 | FIL/USD | 37.300 | 0.3801 | -0.13% | 2.62x |
| 11 | XDC/USD | 26.768 | 0.02356 | -0.38% | 0.86x |
| 12 | WLFI/USD | 18.543 | 0.00615 | -0.33% | 1.15x |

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

- Persisted scans: 4409; predictions: 42793; observations: 2665462.
- Matured sampled outcomes across 1/6/24/48h: 125951; gap abstentions: 40207. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49872428606 · **Generation:** 4409 · **Legacy run:** 49872428606
**Main quote time:** 2026-12-16T18:34:47.032837+00:00 · **Legacy report time:** 2026-12-16T18:35:15.418666+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.1962 | 83.86 | +0.71% | 2.87x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 2 | TAO/USD | 145.856 | 64.33 | -0.62% | 1.80x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 3 | SENT/USD | 0.024002 | 63.76 | +0.13% | 0.67x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 4 | BASED/USD | 0.05212 | 59.68 | -0.06% | 0.38x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 5 | PEPE/USD | 3.529e-06 | 53.38 | -0.93% | 1.13x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | PIEVERSE/USD ⭐ | 4.5795 | 51.98 | -0.15% | 0.80x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 7 | TRUMP/USD ⭐ | 0.7704 | 51.93 | -0.43% | 3.62x | MODERATE 61/100 | VERY_HIGH 72/100 | Watch |
| 8 | FIL/USD | 0.3801 | 51.64 | -0.13% | 2.62x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 9 | ENA/USD | 0.0969 | 45.53 | -0.31% | 1.46x | WEAK 38/100 | HIGH 67/100 | Watch |
| 10 | ZRO/USD | 0.62 | 43.29 | +0.65% | 0.33x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 11 | XDC/USD | 0.02356 | 23.48 | -0.38% | 0.86x | WEAK 12/100 | EXTREME 86/100 | Do nothing |
| 12 | WLFI/USD | 0.00615 | 18.40 | -0.33% | 1.15x | WEAK 9/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.5713 | 81.28 | +0.71% | 3.83x | 2697 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7717 | 52.76 | +0.21% | 2.30x | 5580 | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 3 | HYPE/USD | 62.14 | 50.17 | +0.50% | 1.25x | 17422 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
