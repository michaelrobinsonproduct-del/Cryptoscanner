# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T13:25:16.935465+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49806141535
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 77d4c59c1bafec66777de4e1f79874fecbe3bfe9 (atomic ledger/results publication)
**Ledger generation:** 4385 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.4396 | 96.227 | 80.219 | +4.18% | +0.20% | 4.39x | 8.0 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 40.92 | 74.002 | 57.900 | +0.76% | +0.22% | 5.43x | 4.9 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 23.896 | 73.676 | 75.127 | +3.81% | -0.22% | 0.96x | 6.7 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8153 | 72.638 | 75.560 | +7.56% | -0.16% | 0.79x | 8.6 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.599e-06 | 69.844 | 69.692 | +4.11% | -0.14% | 1.08x | 5.6 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.51 | 67.410 | 59.617 | +0.77% | -0.92% | 2.24x | 1.6 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | POL/USD | 0.05803 | 66.389 | 49.139 | +2.42% | +0.45% | 21.47x | 1.7 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1007 | 61.093 | 65.861 | +4.46% | +0.00% | 0.52x | 19.9 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | CC/USD | 0.07592 | 58.450 | 67.783 | +4.17% | -0.33% | 0.23x | 1.3 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PIEVERSE/USD | 4.6182 | 56.502 | 61.342 | +5.02% | -0.46% | 0.75x | 14.7 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 619.24 | 55.880 | 54.959 | +0.36% | -0.01% | 1.10x | 5.2 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SOL/USD | 55.03 | 53.998 | 56.773 | +0.38% | -0.15% | 0.80x | 1.8 | 2026-12-16T13:25:10.076768+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 80.219 | 150.4396 | +0.20% | 4.39x |
| 2 | TRUMP/USD | 75.560 | 0.8153 | -0.16% | 0.79x |
| 3 | VVV/USD | 75.127 | 23.896 | -0.22% | 0.96x |
| 4 | PEPE/USD | 69.692 | 3.599e-06 | -0.14% | 1.08x |
| 5 | CC/USD | 67.783 | 0.07592 | -0.33% | 0.23x |
| 6 | ENA/USD | 65.861 | 0.1007 | +0.00% | 0.52x |
| 7 | PIEVERSE/USD | 61.342 | 4.6182 | -0.46% | 0.75x |
| 8 | HYPE/USD | 59.617 | 62.51 | -0.92% | 2.24x |
| 9 | LTC/USD | 57.900 | 40.92 | +0.22% | 5.43x |
| 10 | SOL/USD | 56.773 | 55.03 | -0.15% | 0.80x |
| 11 | ZEC/USD | 54.959 | 619.24 | -0.01% | 1.10x |
| 12 | POL/USD | 49.139 | 0.05803 | +0.45% | 21.47x |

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

- Persisted scans: 4385; predictions: 42514; observations: 2651038.
- Matured sampled outcomes across 1/6/24/48h: 124949; gap abstentions: 39836. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49806141535 · **Generation:** 4385 · **Legacy run:** 49806141535
**Main quote time:** 2026-12-16T13:25:16.935465+00:00 · **Legacy report time:** 2026-12-16T13:25:53.707685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.4396 | 96.23 | +0.20% | 4.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 40.92 | 74.00 | +0.22% | 5.43x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 23.896 | 73.68 | -0.22% | 0.96x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | TRUMP/USD | 0.8153 | 72.64 | -0.16% | 0.79x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 5 | PEPE/USD | 3.599e-06 | 69.84 | -0.14% | 1.08x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 62.51 | 67.41 | -0.92% | 2.24x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | POL/USD | 0.05803 | 66.39 | +0.45% | 21.47x | STRONG 88/100 | HIGH 60/100 | Watch |
| 8 | ENA/USD | 0.1007 | 61.09 | +0.00% | 0.52x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | CC/USD | 0.07592 | 58.45 | -0.33% | 0.23x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PIEVERSE/USD | 4.6182 | 56.50 | -0.46% | 0.75x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 11 | ZEC/USD | 619.24 | 55.88 | -0.01% | 1.10x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | SOL/USD | 55.03 | 54.00 | -0.15% | 0.80x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.6307 | 97.83 | +0.20% | 4.39x | 7492 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
