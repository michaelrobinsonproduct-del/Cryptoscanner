# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T18:44:32.748402+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49874519601
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9e56d27981a20313f547434111d0e8c32e87d838 (atomic ledger/results publication)
**Ledger generation:** 4410 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BASED/USD | 0.05492 | 92.542 | 73.832 | +11.11% | +1.92% | 1.91x | 14.6 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 147.4078 | 75.940 | 66.165 | +2.08% | +0.27% | 1.84x | 6.7 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SENT/USD | 0.02428 | 74.652 | 69.784 | +7.07% | +1.51% | 0.73x | 12.3 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | WLD/USD | 0.1991 | 71.317 | 72.885 | +6.93% | -1.10% | 1.39x | 10.0 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.557 | 69.676 | 49.475 | +3.63% | +1.04% | 6.42x | 17.4 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.58 | 69.082 | 59.609 | +0.89% | +0.68% | 1.61x | 3.2 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.551e-06 | 56.608 | 61.349 | +2.72% | -0.14% | 0.60x | 5.6 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ZRO/USD | 0.629 | 55.703 | 57.419 | +4.31% | +1.13% | 0.26x | 15.9 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0983 | 53.307 | 53.050 | +1.97% | +0.51% | 0.77x | 10.2 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7733 | 50.139 | 41.802 | +2.02% | +0.50% | 1.58x | 15.5 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDC/USD | 0.02358 | 46.508 | 29.596 | +0.64% | +0.38% | 3.87x | 12.7 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.508 | 40.962 | 41.433 | +0.33% | +0.38% | 0.76x | 1.8 | 2026-12-16T18:44:24.143518+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BASED/USD | 73.832 | 0.05492 | +1.92% | 1.91x |
| 2 | WLD/USD | 72.885 | 0.1991 | -1.10% | 1.39x |
| 3 | SENT/USD | 69.784 | 0.02428 | +1.51% | 0.73x |
| 4 | TAO/USD | 66.165 | 147.4078 | +0.27% | 1.84x |
| 5 | PEPE/USD | 61.349 | 3.551e-06 | -0.14% | 0.60x |
| 6 | HYPE/USD | 59.609 | 62.58 | +0.68% | 1.61x |
| 7 | ZRO/USD | 57.419 | 0.629 | +1.13% | 0.26x |
| 8 | ENA/USD | 53.050 | 0.0983 | +0.51% | 0.77x |
| 9 | PIEVERSE/USD | 49.475 | 4.557 | +1.04% | 6.42x |
| 10 | TRUMP/USD | 41.802 | 0.7733 | +0.50% | 1.58x |
| 11 | AVAX/USD | 41.433 | 5.508 | +0.38% | 0.76x |
| 12 | XDC/USD | 29.596 | 0.02358 | +0.38% | 3.87x |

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

- Persisted scans: 4410; predictions: 42805; observations: 2666063.
- Matured sampled outcomes across 1/6/24/48h: 125975; gap abstentions: 40219. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49874519601 · **Generation:** 4410 · **Legacy run:** 49874519601
**Main quote time:** 2026-12-16T18:44:32.748402+00:00 · **Legacy report time:** 2026-12-16T18:44:59.041268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.05492 | 92.54 | +1.92% | 1.91x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 147.4078 | 75.94 | +0.27% | 1.84x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | SENT/USD | 0.02428 | 74.65 | +1.51% | 0.73x | MODERATE 62/100 | EXTREME 88/100 | Do nothing |
| 4 | WLD/USD | 0.1991 | 71.32 | -1.10% | 1.39x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 4.557 | 69.68 | +1.04% | 6.42x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 62.58 | 69.08 | +0.68% | 1.61x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 7 | PEPE/USD | 3.551e-06 | 56.61 | -0.14% | 0.60x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ZRO/USD | 0.629 | 55.70 | +1.13% | 0.26x | MODERATE 53/100 | VERY_HIGH 81/100 | Watch |
| 9 | ENA/USD | 0.0983 | 53.31 | +0.51% | 0.77x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 10 | TRUMP/USD ⭐ | 0.7733 | 50.14 | +0.50% | 1.58x | STRONG 75/100 | HIGH 66/100 | Consider small entry |
| 11 | XDC/USD | 0.02358 | 46.51 | +0.38% | 3.87x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 12 | AVAX/USD | 5.508 | 40.96 | +0.38% | 0.76x | MODERATE 50/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.0554 | 83.11 | +1.92% | 1.91x | 4756 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 4.5496 | 76.33 | +1.04% | 6.42x | 2668 | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 147.4081 | 66.36 | +0.27% | 1.84x | 7781 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 62.58 | 60.71 | +0.68% | 1.61x | 17216 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.7733 | 53.32 | +0.50% | 1.58x | 5575 | STRONG 77/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** BASED/USD, TAO/USD, PIEVERSE/USD, HYPE/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
