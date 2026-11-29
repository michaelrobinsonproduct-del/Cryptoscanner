# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T03:08:20.631060+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46218686189
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e16b36c9f6afd9971322ac90d5575f41466353e9 (atomic ledger/results publication)
**Ledger generation:** 2243 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05631 | 120.303 | 99.112 | +6.93% | +1.24% | 3.09x | 1.8 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SYRUP/USD | 0.06743 | 63.315 | 39.891 | +3.06% | +1.69% | 4.22x | 25.2 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ZEC/USD | 729.7 | 58.997 | 63.956 | +1.46% | +0.72% | 0.14x | 2.5 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LINK/USD | 9.09657 | 55.515 | 45.199 | +0.63% | +0.17% | 1.94x | 1.8 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025377 | 54.975 | 33.823 | +0.65% | +1.23% | 5.83x | 4.3 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FUN/USD | 0.01043 | 52.347 | 48.458 | +3.17% | +1.56% | 0.61x | 9.6 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.762 | 40.521 | 40.974 | +0.93% | +0.66% | 0.62x | 13.1 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04727 | 40.087 | 34.105 | +0.68% | +0.19% | 1.50x | 8.5 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.28958 | 30.947 | 40.197 | +1.16% | -0.54% | 0.35x | 7.6 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | BCH/USD | 212.19 | 29.637 | 39.595 | +0.36% | -0.05% | 0.03x | 3.3 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TEL/USD | 0.002325 | 29.387 | 17.600 | +1.13% | -0.64% | 4.50x | 43.0 | 2026-11-29T03:08:14.912328+00:00 | Not calibrated | WEAK 30/100 | EXTREME 95/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 99.112 | 0.05631 | +1.24% | 3.09x |
| 2 | ZEC/USD | 63.956 | 729.7 | +0.72% | 0.14x |
| 3 | FUN/USD | 48.458 | 0.01043 | +1.56% | 0.61x |
| 4 | LINK/USD | 45.199 | 9.09657 | +0.17% | 1.94x |
| 5 | TRUMP/USD | 40.974 | 0.762 | +0.66% | 0.62x |
| 6 | ONDO/USD | 40.197 | 0.28958 | -0.54% | 0.35x |
| 7 | SYRUP/USD | 39.891 | 0.06743 | +1.69% | 4.22x |
| 8 | BCH/USD | 39.595 | 212.19 | -0.05% | 0.03x |
| 9 | SKY/USD | 34.105 | 0.04727 | +0.19% | 1.50x |
| 10 | SENT/USD | 33.823 | 0.025377 | +1.23% | 5.83x |
| 11 | TEL/USD | 17.600 | 0.002325 | -0.64% | 4.50x |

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

- Persisted scans: 2243; predictions: 19712; observations: 1358412.
- Matured sampled outcomes across 1/6/24/48h: 48897; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46218686189 · **Generation:** 2243 · **Legacy run:** 46218686189
**Main quote time:** 2026-11-29T03:08:20.631060+00:00 · **Legacy report time:** 2026-11-29T03:09:20.813777+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05631 | 120.30 | +1.24% | 3.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.06743 | 63.32 | +1.69% | 4.22x | STRONG 87/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD | 729.7 | 59.00 | +0.72% | 0.14x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | LINK/USD ⭐ | 9.09657 | 55.52 | +0.17% | 1.94x | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | SENT/USD | 0.025377 | 54.98 | +1.23% | 5.83x | STRONG 82/100 | HIGH 67/100 | Watch |
| 6 | FUN/USD | 0.01043 | 52.35 | +1.56% | 0.61x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 7 | TRUMP/USD | 0.762 | 40.52 | +0.66% | 0.62x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | SKY/USD ⭐ | 0.04727 | 40.09 | +0.19% | 1.50x | MODERATE 65/100 | HIGH 60/100 | Watch |
| 9 | ONDO/USD | 0.28958 | 30.95 | -0.54% | 0.35x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | BCH/USD | 212.19 | 29.64 | -0.05% | 0.03x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TEL/USD | 0.002325 | 29.39 | -0.64% | 4.50x | WEAK 30/100 | EXTREME 95/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05633 | 100.00 | +1.24% | 3.09x | 19492 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.06743 | 65.43 | +1.69% | 4.22x | 1804 | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 3 | LINK/USD ⭐ | 9.0975 | 51.20 | +0.17% | 1.94x | 4244 | STRONG 71/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD ⭐ | 0.04721 | 33.37 | +0.19% | 1.50x | 5318 | MODERATE 62/100 | HIGH 60/100 | Watch |

**Same-run overlap:** NIGHT/USD, SYRUP/USD, LINK/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
