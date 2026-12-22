# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T12:14:10.527684+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51053772036
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b22333b40016f179d000ce0012ea1fb4804fdcbc (atomic ledger/results publication)
**Ledger generation:** 5015 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 581; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10203 | 98.800 | 91.544 | +5.85% | -0.38% | 1.92x | 8.8 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15293 | 68.678 | 74.636 | +3.56% | -1.80% | 1.30x | 10.5 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 65.76 | 68.429 | 60.577 | +0.91% | +0.03% | 1.77x | 1.5 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 45334 | 65.951 | 60.219 | +0.75% | -0.17% | 1.66x | 0.0 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.74074 | 65.350 | 70.944 | +5.15% | -0.80% | 0.84x | 17.8 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.278608 | 63.136 | 49.887 | +0.42% | -0.04% | 2.35x | 0.1 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.08357 | 56.137 | 62.278 | +4.12% | -1.40% | 1.08x | 9.6 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | ZEC/USD | 614.96 | 52.965 | 59.620 | +0.94% | +0.00% | 0.33x | 3.9 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 41.98 | 46.640 | 54.384 | +0.77% | -0.45% | 0.45x | 2.4 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | WLD/USD | 0.2458 | 41.639 | 52.877 | +2.80% | -2.35% | 1.05x | 12.2 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 11 | CAP/USD | 0.096308 | 39.735 | 35.010 | +0.84% | +0.04% | 1.45x | 6.1 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |
| 12 | BNB/USD | 442.57 | 36.203 | 38.694 | +0.36% | -0.21% | 0.85x | 2.3 | 2026-12-22T12:14:02.386712+00:00 | Not calibrated | WEAK 23/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.544 | 0.10203 | -0.38% | 1.92x |
| 2 | ONDO/USD | 74.636 | 0.15293 | -1.80% | 1.30x |
| 3 | DGAI/USD | 70.944 | 0.74074 | -0.80% | 0.84x |
| 4 | CC/USD | 62.278 | 0.08357 | -1.40% | 1.08x |
| 5 | HYPE/USD | 60.577 | 65.76 | +0.03% | 1.77x |
| 6 | XBT/USD | 60.219 | 45334 | -0.17% | 1.66x |
| 7 | ZEC/USD | 59.620 | 614.96 | +0.00% | 0.33x |
| 8 | LTC/USD | 54.384 | 41.98 | -0.45% | 0.45x |
| 9 | WLD/USD | 52.877 | 0.2458 | -2.35% | 1.05x |
| 10 | TRX/USD | 49.887 | 0.278608 | -0.04% | 2.35x |
| 11 | BNB/USD | 38.694 | 442.57 | -0.21% | 0.85x |
| 12 | CAP/USD | 35.010 | 0.096308 | +0.04% | 1.45x |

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

- Persisted scans: 5015; predictions: 48835; observations: 3029885.
- Matured sampled outcomes across 1/6/24/48h: 142995; gap abstentions: 48863. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51053772036 · **Generation:** 5015 · **Legacy run:** 51053772036
**Main quote time:** 2026-12-22T12:14:10.527684+00:00 · **Legacy report time:** 2026-12-22T12:14:48.582704+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10203 | 98.80 | -0.38% | 1.92x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD | 0.15293 | 68.68 | -1.80% | 1.30x | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | HYPE/USD | 65.76 | 68.43 | +0.03% | 1.77x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 45334 | 65.95 | -0.17% | 1.66x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD | 0.74074 | 65.35 | -0.80% | 0.84x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | TRX/USD | 0.278608 | 63.14 | -0.04% | 2.35x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.08357 | 56.14 | -1.40% | 1.08x | WEAK 38/100 | VERY_HIGH 72/100 | Do nothing |
| 8 | ZEC/USD | 614.96 | 52.97 | +0.00% | 0.33x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 41.98 | 46.64 | -0.45% | 0.45x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | WLD/USD | 0.2458 | 41.64 | -2.35% | 1.05x | WEAK 26/100 | VERY_HIGH 78/100 | Do nothing |
| 11 | CAP/USD | 0.096308 | 39.74 | +0.04% | 1.45x | MODERATE 55/100 | HIGH 60/100 | Watch |
| 12 | BNB/USD | 442.57 | 36.20 | -0.21% | 0.85x | WEAK 23/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
