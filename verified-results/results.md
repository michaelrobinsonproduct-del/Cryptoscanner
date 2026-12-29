# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:17:56.647279+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52508629943
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06fd317de6cc57dcc9517a35cab593d620aaba50 (atomic ledger/results publication)
**Ledger generation:** 5794 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09489 | 80.238 | 85.694 | +7.22% | +0.11% | 0.40x | 10.5 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2184 | 71.953 | 57.065 | +0.55% | -0.02% | 5.28x | 3.6 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3169 | 69.762 | 72.421 | +7.68% | -0.09% | 0.78x | 9.5 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | KMNO/USD | 0.01838 | 63.756 | 55.480 | +4.61% | -1.34% | 6.90x | 16.4 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | VVV/USD | 37.737 | 60.635 | 69.171 | +2.78% | -1.38% | 0.84x | 10.6 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003294 | 58.504 | 58.279 | +3.88% | +0.55% | 0.75x | 3.0 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TRX/USD | 0.285764 | 56.776 | 40.750 | +0.52% | +0.21% | 6.77x | 1.5 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00039985 | 55.915 | 58.181 | +7.55% | -1.08% | 1.31x | 37.9 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | ZEREBRO/USD | 0.02202 | 54.478 | 59.597 | +5.41% | -0.77% | 0.87x | 18.2 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | PROS/USD | 0.5811 | 51.846 | 47.512 | +3.14% | +0.45% | 1.21x | 10.3 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.10817 | 50.101 | 50.291 | +1.46% | -0.33% | 1.15x | 9.2 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ZAMA/USD | 0.02963 | 41.593 | 44.495 | +2.38% | +0.00% | 0.71x | 6.8 | 2026-12-29T11:17:49.471806+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 85.694 | 0.09489 | +0.11% | 0.40x |
| 2 | GRASS/USD | 72.421 | 0.3169 | -0.09% | 0.78x |
| 3 | VVV/USD | 69.171 | 37.737 | -1.38% | 0.84x |
| 4 | ZEREBRO/USD | 59.597 | 0.02202 | -0.77% | 0.87x |
| 5 | PENGU/USD | 58.279 | 0.003294 | +0.55% | 0.75x |
| 6 | AKE/USD | 58.181 | 0.00039985 | -1.08% | 1.31x |
| 7 | NEAR/USD | 57.065 | 2.2184 | -0.02% | 5.28x |
| 8 | KMNO/USD | 55.480 | 0.01838 | -1.34% | 6.90x |
| 9 | ALGO/USD | 50.291 | 0.10817 | -0.33% | 1.15x |
| 10 | PROS/USD | 47.512 | 0.5811 | +0.45% | 1.21x |
| 11 | ZAMA/USD | 44.495 | 0.02963 | +0.00% | 0.71x |
| 12 | TRX/USD | 40.750 | 0.285764 | +0.21% | 6.77x |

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

- Persisted scans: 5794; predictions: 55620; observations: 3498989.
- Matured sampled outcomes across 1/6/24/48h: 169311; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52508629943 · **Generation:** 5794 · **Legacy run:** 52508629943
**Main quote time:** 2026-12-29T11:17:56.647279+00:00 · **Legacy report time:** 2026-12-29T11:18:30.523436+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09489 | 80.24 | +0.11% | 0.40x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 2 | NEAR/USD | 2.2184 | 71.95 | -0.02% | 5.28x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.3169 | 69.76 | -0.09% | 0.78x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 4 | KMNO/USD | 0.01838 | 63.76 | -1.34% | 6.90x | MODERATE 57/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | VVV/USD | 37.737 | 60.64 | -1.38% | 0.84x | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | PENGU/USD | 0.003294 | 58.50 | +0.55% | 0.75x | MODERATE 59/100 | VERY_HIGH 75/100 | Watch |
| 7 | TRX/USD | 0.285764 | 56.78 | +0.21% | 6.77x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | AKE/USD | 0.00039985 | 55.91 | -1.08% | 1.31x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | ZEREBRO/USD | 0.02202 | 54.48 | -0.77% | 0.87x | WEAK 27/100 | EXTREME 86/100 | Do nothing |
| 10 | PROS/USD ⭐ | 0.5811 | 51.85 | +0.45% | 1.21x | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 11 | ALGO/USD | 0.10817 | 50.10 | -0.33% | 1.15x | WEAK 35/100 | HIGH 68/100 | Watch |
| 12 | ZAMA/USD | 0.02963 | 41.59 | +0.00% | 0.71x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.5818 | 67.07 | +0.45% | 1.21x | 2061 | STRONG 79/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
