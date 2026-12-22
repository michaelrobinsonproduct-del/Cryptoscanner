# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T19:09:21.274125+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51144053799
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 32d84df53bdd9d36ac5c9ccfe872fe5ac688fa68 (atomic ledger/results publication)
**Ledger generation:** 5056 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10552 | 108.226 | 94.789 | +9.47% | -0.31% | 2.97x | 10.4 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15306 | 74.502 | 74.287 | +3.64% | +0.36% | 0.84x | 12.4 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 3 | MON/USD | 0.00775 | 61.257 | 50.991 | +4.31% | +1.43% | 1.31x | 25.8 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XBT/USD | 45163.1 | 61.238 | 57.560 | +0.37% | -0.09% | 1.41x | 0.0 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.08288 | 59.273 | 63.073 | +3.26% | -0.70% | 0.97x | 4.8 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DCR/USD | 7.424 | 54.542 | 40.216 | +1.70% | -0.13% | 7.16x | 5.4 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | W/USD | 0.006212 | 52.508 | 34.929 | +1.47% | +0.52% | 2.67x | 12.9 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278755 | 45.543 | 49.559 | +0.47% | -0.01% | 0.60x | 2.7 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4242 | 38.813 | 36.578 | +0.36% | +0.70% | 0.87x | 5.6 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | FET/USD | 0.0794 | 35.458 | 24.935 | +0.51% | -0.50% | 2.30x | 25.3 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 11 | CAP/USD | 0.096621 | 32.291 | 38.522 | +1.17% | +0.08% | 0.34x | 6.1 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ATOM/USD | 0.9127 | 29.067 | 36.155 | +1.44% | -0.39% | 0.49x | 11.0 | 2026-12-22T19:09:13.975064+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.789 | 0.10552 | -0.31% | 2.97x |
| 2 | ONDO/USD | 74.287 | 0.15306 | +0.36% | 0.84x |
| 3 | CC/USD | 63.073 | 0.08288 | -0.70% | 0.97x |
| 4 | XBT/USD | 57.560 | 45163.1 | -0.09% | 1.41x |
| 5 | MON/USD | 50.991 | 0.00775 | +1.43% | 1.31x |
| 6 | TRX/USD | 49.559 | 0.278755 | -0.01% | 0.60x |
| 7 | DCR/USD | 40.216 | 7.424 | -0.13% | 7.16x |
| 8 | CAP/USD | 38.522 | 0.096621 | +0.08% | 0.34x |
| 9 | PEARL/USD | 36.578 | 1.4242 | +0.70% | 0.87x |
| 10 | ATOM/USD | 36.155 | 0.9127 | -0.39% | 0.49x |
| 11 | W/USD | 34.929 | 0.006212 | +0.52% | 2.67x |
| 12 | FET/USD | 24.935 | 0.0794 | -0.50% | 2.30x |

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

- Persisted scans: 5056; predictions: 49297; observations: 3054066.
- Matured sampled outcomes across 1/6/24/48h: 144108; gap abstentions: 49169. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1006 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51144053799 · **Generation:** 5056 · **Legacy run:** 51144053799
**Main quote time:** 2026-12-22T19:09:21.274125+00:00 · **Legacy report time:** 2026-12-22T19:10:11.983368+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10552 | 108.23 | -0.31% | 2.97x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | ONDO/USD | 0.15306 | 74.50 | +0.36% | 0.84x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 3 | MON/USD ⭐ | 0.00775 | 61.26 | +1.43% | 1.31x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 4 | XBT/USD | 45163.1 | 61.24 | -0.09% | 1.41x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.08288 | 59.27 | -0.70% | 0.97x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | DCR/USD | 7.424 | 54.54 | -0.13% | 7.16x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 7 | W/USD | 0.006212 | 52.51 | +0.52% | 2.67x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 8 | TRX/USD | 0.278755 | 45.54 | -0.01% | 0.60x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4242 | 38.81 | +0.70% | 0.87x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | FET/USD | 0.0794 | 35.46 | -0.50% | 2.30x | WEAK 38/100 | VERY_HIGH 78/100 | Watch |
| 11 | CAP/USD | 0.096621 | 32.29 | +0.08% | 0.34x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | ATOM/USD | 0.9127 | 29.07 | -0.39% | 0.49x | WEAK 15/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00777 | 76.05 | +1.70% | 1.01x | 2480 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
