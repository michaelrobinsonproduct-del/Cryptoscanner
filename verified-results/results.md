# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T09:20:59.018235+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47304681937
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 58b64fabd89ccbf98b47785a8d1d092922f0ec9d (atomic ledger/results publication)
**Ledger generation:** 2979 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10019 | 104.079 | 95.001 | +6.62% | +2.88% | 0.47x | 10.0 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02295 | 72.981 | 63.122 | +6.00% | +0.61% | 1.68x | 21.8 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | TRIA/USD | 0.002592 | 39.099 | 40.322 | +3.31% | +0.86% | 0.45x | 27.1 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.04588 | 38.968 | 34.605 | +0.37% | +0.07% | 1.40x | 4.4 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | MODERATE 54/100 | HIGH 60/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004455 | 37.702 | 36.964 | +1.23% | +1.64% | 0.25x | 11.2 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8207 | 35.232 | 42.020 | +0.27% | +0.16% | 0.24x | 4.9 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | RARE/USD | 0.01148 | 32.709 | 59.081 | +5.90% | -6.06% | 0.86x | 26.2 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | WEAK 11/100 | EXTREME 96/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.091502 | 31.730 | 36.708 | +1.62% | +0.51% | 0.25x | 14.7 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | WIF/USD | 0.137 | 31.246 | 39.139 | +1.48% | +0.07% | 0.17x | 7.3 | 2026-12-04T09:20:53.285503+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.001 | 0.10019 | +2.88% | 0.47x |
| 2 | STABLE/USD | 63.122 | 0.02295 | +0.61% | 1.68x |
| 3 | RARE/USD | 59.081 | 0.01148 | -6.06% | 0.86x |
| 4 | TRUMP/USD | 42.020 | 0.8207 | +0.16% | 0.24x |
| 5 | TRIA/USD | 40.322 | 0.002592 | +0.86% | 0.45x |
| 6 | WIF/USD | 39.139 | 0.137 | +0.07% | 0.17x |
| 7 | BILL/USD | 36.964 | 0.004455 | +1.64% | 0.25x |
| 8 | CAP/USD | 36.708 | 0.091502 | +0.51% | 0.25x |
| 9 | XPL/USD | 34.605 | 0.04588 | +0.07% | 1.40x |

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

- Persisted scans: 2979; predictions: 27190; observations: 1807172.
- Matured sampled outcomes across 1/6/24/48h: 74900; gap abstentions: 29713. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47304681937 · **Generation:** 2979 · **Legacy run:** 47304681937
**Main quote time:** 2026-12-04T09:20:59.018235+00:00 · **Legacy report time:** 2026-12-04T09:21:43.640159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10019 | 104.08 | +2.88% | 0.47x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02295 | 72.98 | +0.61% | 1.68x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 3 | TRIA/USD | 0.002592 | 39.10 | +0.86% | 0.45x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 4 | XPL/USD ⭐ | 0.04588 | 38.97 | +0.07% | 1.40x | MODERATE 64/100 | HIGH 60/100 | Watch |
| 5 | BILL/USD | 0.004455 | 37.70 | +1.64% | 0.25x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 6 | TRUMP/USD | 0.8207 | 35.23 | +0.16% | 0.24x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 7 | RARE/USD | 0.01148 | 32.71 | -6.06% | 0.86x | WEAK 11/100 | EXTREME 96/100 | Do nothing |
| 8 | CAP/USD | 0.091502 | 31.73 | +0.51% | 0.25x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 9 | WIF/USD | 0.137 | 31.25 | +0.07% | 0.17x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02298 | 75.75 | +0.61% | 1.68x | 3320 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |
| 2 | XPL/USD ⭐ | 0.0459 | 31.31 | +0.07% | 1.40x | 7374 | MODERATE 61/100 | HIGH 60/100 | Watch |

**Same-run overlap:** STABLE/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
