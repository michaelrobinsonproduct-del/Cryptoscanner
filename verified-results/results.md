# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T13:33:32.246999+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51069763681
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f49ecbf4db5564353f9d975535003f6773f02c1c (atomic ledger/results publication)
**Ledger generation:** 5023 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10223 | 106.397 | 93.978 | +6.06% | -0.52% | 4.44x | 6.9 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15305 | 85.717 | 75.218 | +3.64% | +0.85% | 1.63x | 10.5 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | FOLD/USD | 0.02503 | 81.457 | 66.457 | +7.52% | +0.00% | 2.78x | 19.9 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2459 | 67.073 | 55.346 | +2.84% | +1.20% | 1.57x | 8.1 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.73294 | 60.622 | 62.223 | +4.04% | -0.12% | 0.90x | 19.1 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | XBT/USD | 45142.9 | 54.814 | 57.246 | +0.32% | +0.10% | 0.71x | 0.0 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 42.02 | 54.063 | 53.383 | +0.86% | +0.36% | 0.89x | 4.8 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278263 | 52.916 | 47.709 | +0.29% | +0.09% | 1.47x | 2.2 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BNB/USD | 442.11 | 52.595 | 37.516 | +0.25% | +0.02% | 4.36x | 3.4 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4331 | 47.348 | 40.542 | +0.99% | +0.97% | 1.20x | 4.9 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 11 | CC/USD | 0.0818 | 43.614 | 48.946 | +1.92% | +0.33% | 0.30x | 6.1 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DCR/USD | 7.437 | 37.096 | 40.133 | +1.88% | -0.04% | 0.72x | 8.1 | 2026-12-22T13:33:23.256368+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.978 | 0.10223 | -0.52% | 4.44x |
| 2 | ONDO/USD | 75.218 | 0.15305 | +0.85% | 1.63x |
| 3 | FOLD/USD | 66.457 | 0.02503 | +0.00% | 2.78x |
| 4 | DGAI/USD | 62.223 | 0.73294 | -0.12% | 0.90x |
| 5 | XBT/USD | 57.246 | 45142.9 | +0.10% | 0.71x |
| 6 | WLD/USD | 55.346 | 0.2459 | +1.20% | 1.57x |
| 7 | LTC/USD | 53.383 | 42.02 | +0.36% | 0.89x |
| 8 | CC/USD | 48.946 | 0.0818 | +0.33% | 0.30x |
| 9 | TRX/USD | 47.709 | 0.278263 | +0.09% | 1.47x |
| 10 | PEARL/USD | 40.542 | 1.4331 | +0.97% | 1.20x |
| 11 | DCR/USD | 40.133 | 7.437 | -0.04% | 0.72x |
| 12 | BNB/USD | 37.516 | 442.11 | +0.02% | 4.36x |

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

- Persisted scans: 5023; predictions: 48927; observations: 3034554.
- Matured sampled outcomes across 1/6/24/48h: 143193; gap abstentions: 48929. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51069763681 · **Generation:** 5023 · **Legacy run:** 51069763681
**Main quote time:** 2026-12-22T13:33:32.246999+00:00 · **Legacy report time:** 2026-12-22T13:34:24.934159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10223 | 106.40 | -0.52% | 4.44x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15305 | 85.72 | +0.85% | 1.63x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | FOLD/USD | 0.02503 | 81.46 | +0.00% | 2.78x | STRONG 81/100 | VERY_HIGH 73/100 | Watch |
| 4 | WLD/USD ⭐ | 0.2459 | 67.07 | +1.20% | 1.57x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | DGAI/USD | 0.73294 | 60.62 | -0.12% | 0.90x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | XBT/USD | 45142.9 | 54.81 | +0.10% | 0.71x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 42.02 | 54.06 | +0.36% | 0.89x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | TRX/USD ⭐ | 0.278263 | 52.92 | +0.09% | 1.47x | STRONG 71/100 | HIGH 55/100 | Watch |
| 9 | BNB/USD | 442.11 | 52.59 | +0.02% | 4.36x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | PEARL/USD | 1.4331 | 47.35 | +0.97% | 1.20x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 11 | CC/USD | 0.0818 | 43.61 | +0.33% | 0.30x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | DCR/USD | 7.437 | 37.10 | -0.04% | 0.72x | WEAK 24/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1533 | 87.71 | +0.85% | 1.63x | 30016 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2472 | 74.26 | +1.20% | 1.57x | 6785 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | GBP/USD | 1.2802 | 62.85 | +0.14% | 3.77x | 27424 | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | TRX/USD ⭐ | 0.278254 | 50.85 | +0.09% | 1.47x | 5602 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ONDO/USD, WLD/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
