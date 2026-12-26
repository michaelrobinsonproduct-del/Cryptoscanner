# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T13:26:38.098310+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51953435744
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed9e50cfc691280affbd4dd5fe2e733ca8204ae8 (atomic ledger/results publication)
**Ledger generation:** 5477 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 177.3318 | 63.077 | 64.421 | +2.07% | -0.08% | 0.90x | 10.2 | 2026-12-26T13:26:33.984807+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 2 | CAP/USD | 0.106667 | 60.039 | 51.666 | +1.80% | -0.34% | 2.00x | 0.1 | 2026-12-26T13:26:33.984807+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00914 | 53.906 | 58.437 | +6.28% | +0.00% | 0.55x | 32.9 | 2026-12-26T13:26:33.984807+00:00 | Not calibrated | WEAK 37/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.09101 | 50.226 | 53.014 | +2.59% | -0.29% | 0.86x | 7.7 | 2026-12-26T13:26:33.984807+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.71438 | 49.808 | 32.246 | +1.29% | +0.51% | 2.83x | 41.6 | 2026-12-26T13:26:33.984807+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | VVV/USD | 32.612 | 29.771 | 33.970 | +0.52% | -0.38% | 0.77x | 8.0 | 2026-12-26T13:26:33.984807+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 64.421 | 177.3318 | -0.08% | 0.90x |
| 2 | FUN/USD | 58.437 | 0.00914 | +0.00% | 0.55x |
| 3 | CC/USD | 53.014 | 0.09101 | -0.29% | 0.86x |
| 4 | CAP/USD | 51.666 | 0.106667 | -0.34% | 2.00x |
| 5 | VVV/USD | 33.970 | 32.612 | -0.38% | 0.77x |
| 6 | DGAI/USD | 32.246 | 0.71438 | +0.51% | 2.83x |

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

- Persisted scans: 5477; predictions: 53054; observations: 3307440.
- Matured sampled outcomes across 1/6/24/48h: 159763; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51953435744 · **Generation:** 5477 · **Legacy run:** 51953435744
**Main quote time:** 2026-12-26T13:26:38.098310+00:00 · **Legacy report time:** 2026-12-26T13:27:09.587528+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 177.3318 | 63.08 | -0.08% | 0.90x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 2 | CAP/USD | 0.106667 | 60.04 | -0.34% | 2.00x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | FUN/USD | 0.00914 | 53.91 | +0.00% | 0.55x | WEAK 37/100 | EXTREME 94/100 | Do nothing |
| 4 | CC/USD | 0.09101 | 50.23 | -0.29% | 0.86x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 5 | DGAI/USD ⭐ | 0.71438 | 49.81 | +0.51% | 2.83x | STRONG 75/100 | VERY_HIGH 77/100 | Watch |
| 6 | VVV/USD | 32.612 | 29.77 | -0.38% | 0.77x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71853 | 61.86 | +0.51% | 2.83x | 38974 | STRONG 81/100 | VERY_HIGH 77/100 | Watch |
| 2 | ZEC/USD | 812.08 | 54.18 | +0.10% | 3.74x | 23691 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
