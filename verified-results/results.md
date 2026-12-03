# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T13:58:36.685203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47120710522
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 58003a7b057874116e5b85f15f8218fc86f60d47 (atomic ledger/results publication)
**Ledger generation:** 2868 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2571 | 82.637 | 78.302 | +3.68% | +1.75% | 0.56x | 4.9 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PAXG/USD | 3731.98 | 67.247 | 73.788 | +2.83% | -0.24% | 0.47x | 2.0 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | CT/USD | 0.1436 | 63.676 | 66.094 | +6.77% | +0.63% | 0.44x | 21.0 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.7932 | 63.521 | 51.124 | +2.27% | +1.85% | 1.31x | 7.6 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SHX/USD | 0.003299 | 56.897 | 38.232 | +3.09% | +0.73% | 2.51x | 30.4 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XAUT/USD | 3734 | 55.804 | 57.316 | +2.81% | -0.26% | 0.98x | 0.5 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | INJ/USD | 6.105 | 44.017 | 47.209 | +1.34% | +0.70% | 0.33x | 13.1 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BAT/USD | 0.0726 | 42.778 | 34.402 | +2.50% | +0.41% | 1.63x | 30.2 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | CLOUD/USD | 0.0545 | 39.083 | 53.927 | +4.61% | -2.85% | 0.94x | 18.3 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | WEAK 20/100 | EXTREME 90/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.04599 | 38.809 | 36.808 | +1.19% | +0.87% | 0.77x | 8.7 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ZBCN/USD | 0.001576 | 37.969 | 30.596 | +1.09% | +1.49% | 0.99x | 19.1 | 2026-12-03T13:58:32.206816+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 78.302 | 3.2571 | +1.75% | 0.56x |
| 2 | PAXG/USD | 73.788 | 3731.98 | -0.24% | 0.47x |
| 3 | CT/USD | 66.094 | 0.1436 | +0.63% | 0.44x |
| 4 | XAUT/USD | 57.316 | 3734 | -0.26% | 0.98x |
| 5 | CLOUD/USD | 53.927 | 0.0545 | -2.85% | 0.94x |
| 6 | TRUMP/USD | 51.124 | 0.7932 | +1.85% | 1.31x |
| 7 | INJ/USD | 47.209 | 6.105 | +0.70% | 0.33x |
| 8 | SHX/USD | 38.232 | 0.003299 | +0.73% | 2.51x |
| 9 | XPL/USD | 36.808 | 0.04599 | +0.87% | 0.77x |
| 10 | BAT/USD | 34.402 | 0.0726 | +0.41% | 1.63x |
| 11 | ZBCN/USD | 30.596 | 0.001576 | +1.49% | 0.99x |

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

- Persisted scans: 2868; predictions: 26119; observations: 1739567.
- Matured sampled outcomes across 1/6/24/48h: 72758; gap abstentions: 27351. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 393 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47120710522 · **Generation:** 2868 · **Legacy run:** 47120710522
**Main quote time:** 2026-12-03T13:58:36.685203+00:00 · **Legacy report time:** 2026-12-03T13:59:24.780510+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2571 | 82.64 | +1.75% | 0.56x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 2 | PAXG/USD | 3731.98 | 67.25 | -0.24% | 0.47x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 3 | CT/USD | 0.1436 | 63.68 | +0.63% | 0.44x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |
| 4 | TRUMP/USD ⭐ | 0.7932 | 63.52 | +1.85% | 1.31x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | SHX/USD ⭐ | 0.003299 | 56.90 | +0.73% | 2.51x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 6 | XAUT/USD | 3734 | 55.80 | -0.26% | 0.98x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | INJ/USD | 6.105 | 44.02 | +0.70% | 0.33x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | BAT/USD ⭐ | 0.0726 | 42.78 | +0.41% | 1.63x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 9 | CLOUD/USD | 0.0545 | 39.08 | -2.85% | 0.94x | WEAK 20/100 | EXTREME 90/100 | Do nothing |
| 10 | XPL/USD | 0.04599 | 38.81 | +0.87% | 0.77x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 11 | ZBCN/USD | 0.001576 | 37.97 | +1.49% | 0.99x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD ⭐ | 0.003299 | 66.25 | +0.73% | 2.51x | 2377 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7937 | 62.23 | +1.85% | 1.31x | 6905 | STRONG 81/100 | HIGH 61/100 | Watch |
| 3 | BAT/USD ⭐ | 0.0728 | 59.91 | +0.41% | 1.63x | 2586 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TRUMP/USD, SHX/USD, BAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
