# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T03:39:17.058100+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48465413021
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 315d9212e567387c34a7ba7eb297e4f8d10c1186 (atomic ledger/results publication)
**Ledger generation:** 3626 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08146 | 93.853 | 74.614 | +5.93% | +0.85% | 7.18x | 19.6 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.597 | 85.281 | 67.457 | +2.99% | +0.56% | 9.86x | 7.8 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 804.44 | 81.344 | 60.710 | +1.22% | +1.13% | 3.37x | 5.7 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 362.39 | 80.752 | 63.159 | +1.44% | +0.52% | 7.74x | 3.9 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | DOT/USD | 0.5436 | 68.291 | 49.401 | +0.95% | +0.78% | 6.77x | 3.7 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 151.131 | 57.159 | 56.397 | +0.67% | +0.25% | 0.95x | 6.6 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | FET/USD | 0.0878 | 54.151 | 42.765 | +1.04% | +1.38% | 1.45x | 22.8 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 8 | CC/USD | 0.07039 | 51.246 | 33.537 | +0.31% | +0.54% | 3.94x | 7.1 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4518 | 36.296 | 33.425 | +0.92% | -0.25% | 1.41x | 11.0 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | JUP/USD | 0.20624 | 27.832 | 32.803 | +1.06% | +0.38% | 0.31x | 12.6 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | EUL/USD | 0.7381 | 17.804 | 24.089 | +1.53% | +0.46% | 0.14x | 35.3 | 2026-12-10T03:39:08.458821+00:00 | Not calibrated | WEAK 24/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 74.614 | 0.08146 | +0.85% | 7.18x |
| 2 | VVV/USD | 67.457 | 25.597 | +0.56% | 9.86x |
| 3 | XMR/USD | 63.159 | 362.39 | +0.52% | 7.74x |
| 4 | ZEC/USD | 60.710 | 804.44 | +1.13% | 3.37x |
| 5 | TAO/USD | 56.397 | 151.131 | +0.25% | 0.95x |
| 6 | DOT/USD | 49.401 | 0.5436 | +0.78% | 6.77x |
| 7 | FET/USD | 42.765 | 0.0878 | +1.38% | 1.45x |
| 8 | CC/USD | 33.537 | 0.07039 | +0.54% | 3.94x |
| 9 | PEARL/USD | 33.425 | 1.4518 | -0.25% | 1.41x |
| 10 | JUP/USD | 32.803 | 0.20624 | +0.38% | 0.31x |
| 11 | EUL/USD | 24.089 | 0.7381 | +0.46% | 0.14x |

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

- Persisted scans: 3626; predictions: 34086; observations: 2196914.
- Matured sampled outcomes across 1/6/24/48h: 96022; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 635 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48465413021 · **Generation:** 3626 · **Legacy run:** 48465413021
**Main quote time:** 2026-12-10T03:39:17.058100+00:00 · **Legacy report time:** 2026-12-10T03:39:53.350270+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08146 | 93.85 | +0.85% | 7.18x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.597 | 85.28 | +0.56% | 9.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 804.44 | 81.34 | +1.13% | 3.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 362.39 | 80.75 | +0.52% | 7.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DOT/USD ⭐ | 0.5436 | 68.29 | +0.78% | 6.77x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD | 151.131 | 57.16 | +0.25% | 0.95x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | FET/USD ⭐ | 0.0878 | 54.15 | +1.38% | 1.45x | STRONG 72/100 | HIGH 67/100 | Watch |
| 8 | CC/USD ⭐ | 0.07039 | 51.25 | +0.54% | 3.94x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 9 | PEARL/USD | 1.4518 | 36.30 | -0.25% | 1.41x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | JUP/USD | 0.20624 | 27.83 | +0.38% | 0.31x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 11 | EUL/USD | 0.7381 | 17.80 | +0.46% | 0.14x | WEAK 24/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08146 | 88.30 | +0.85% | 7.18x | 12435 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.626 | 81.25 | +0.56% | 9.86x | 10462 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 362.39 | 64.50 | +0.52% | 7.74x | 8270 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD ⭐ | 0.5436 | 63.78 | +0.78% | 6.77x | 10230 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 803.37 | 63.01 | +1.13% | 3.37x | 28458 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | FET/USD ⭐ | 0.0878 | 50.51 | +1.38% | 1.45x | 8372 | STRONG 70/100 | HIGH 67/100 | Watch |
| 7 | CC/USD ⭐ | 0.07039 | 41.95 | +0.54% | 3.94x | 4329 | STRONG 86/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUST/USD, VVV/USD, ZEC/USD, XMR/USD, DOT/USD, FET/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
