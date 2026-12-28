# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T20:28:26.904742+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52377663610
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a709e85dc954f479ab9d7902e5c9da14857f2213 (atomic ledger/results publication)
**Ledger generation:** 5706 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00943 | 111.747 | 78.595 | +7.40% | +3.63% | 3.34x | 10.6 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | ZEC/USD | 816.16 | 87.941 | 70.494 | +2.65% | +0.49% | 2.93x | 6.1 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10564 | 81.207 | 63.978 | +3.36% | +0.45% | 8.73x | 5.7 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | RIVER/USD | 1.3873 | 60.508 | 56.314 | +4.23% | +0.46% | 1.19x | 11.6 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03965 | 46.397 | 47.977 | +1.20% | +0.46% | 0.61x | 7.6 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.3679 | 42.433 | 45.291 | +1.77% | +0.08% | 0.67x | 5.8 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71605 | 34.257 | 34.191 | +0.44% | -0.09% | 1.05x | 24.3 | 2026-12-28T20:28:21.941860+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.595 | 0.00943 | +3.63% | 3.34x |
| 2 | ZEC/USD | 70.494 | 816.16 | +0.49% | 2.93x |
| 3 | ALGO/USD | 63.978 | 0.10564 | +0.45% | 8.73x |
| 4 | RIVER/USD | 56.314 | 1.3873 | +0.46% | 1.19x |
| 5 | NIGHT/USD | 47.977 | 0.03965 | +0.46% | 0.61x |
| 6 | PEARL/USD | 45.291 | 1.3679 | +0.08% | 0.67x |
| 7 | DGAI/USD | 34.191 | 0.71605 | -0.09% | 1.05x |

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

- Persisted scans: 5706; predictions: 54686; observations: 3445758.
- Matured sampled outcomes across 1/6/24/48h: 167015; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52377663610 · **Generation:** 5706 · **Legacy run:** 52377663610
**Main quote time:** 2026-12-28T20:28:26.904742+00:00 · **Legacy report time:** 2026-12-28T20:28:57.846316+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00943 | 111.75 | +3.63% | 3.34x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | ZEC/USD ⭐ | 816.16 | 87.94 | +0.49% | 2.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10564 | 81.21 | +0.45% | 8.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD ⭐ | 1.3873 | 60.51 | +0.46% | 1.19x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 5 | NIGHT/USD | 0.03965 | 46.40 | +0.46% | 0.61x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEARL/USD | 1.3679 | 42.43 | +0.08% | 0.67x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |
| 7 | DGAI/USD | 0.71605 | 34.26 | -0.09% | 1.05x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00942 | 91.34 | +3.63% | 3.34x | 5423 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | VVV/USD | 36.624 | 89.91 | +1.49% | 1.11x | 11147 | STRONG 70/100 | VERY_HIGH 74/100 | Watch |
| 3 | ZEC/USD ⭐ | 816.03 | 80.30 | +0.49% | 2.93x | 28711 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.10536 | 76.30 | +0.45% | 8.73x | 6148 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | RIVER/USD ⭐ | 1.3873 | 73.63 | +0.46% | 1.19x | 3295 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** MON/USD, ZEC/USD, ALGO/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
