# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T22:03:29.305761+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52622795071
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e5ad426969fa60a69046ec5dc9fb1248f8d7e54f (atomic ledger/results publication)
**Ledger generation:** 5857 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 861.82 | 97.556 | 91.052 | +5.48% | +0.32% | 1.49x | 4.6 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11399 | 94.170 | 96.931 | +6.92% | +0.70% | 0.38x | 6.1 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05774 | 74.552 | 76.975 | +5.95% | -0.47% | 0.99x | 20.8 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.103638 | 66.872 | 56.938 | +3.86% | -0.16% | 2.08x | 6.1 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.3996 | 65.216 | 56.825 | +3.06% | -1.32% | 4.93x | 3.6 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003227 | 60.238 | 51.701 | +1.77% | +0.56% | 1.57x | 3.1 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | BASED/USD | 0.0612 | 58.207 | 65.660 | +9.82% | -0.66% | 0.58x | 22.9 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.286189 | 56.205 | 41.180 | +0.67% | +0.00% | 3.52x | 1.8 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XMR/USD | 394.36 | 49.832 | 44.703 | +0.29% | +0.62% | 1.20x | 5.3 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AKT/USD | 0.35 | 37.959 | 25.637 | +0.43% | +0.20% | 2.13x | 17.2 | 2026-12-29T22:03:23.660031+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.931 | 0.11399 | +0.70% | 0.38x |
| 2 | ZEC/USD | 91.052 | 861.82 | +0.32% | 1.49x |
| 3 | STRK/USD | 76.975 | 0.05774 | -0.47% | 0.99x |
| 4 | BASED/USD | 65.660 | 0.0612 | -0.66% | 0.58x |
| 5 | CAP/USD | 56.938 | 0.103638 | -0.16% | 2.08x |
| 6 | PEARL/USD | 56.825 | 1.3996 | -1.32% | 4.93x |
| 7 | PENGU/USD | 51.701 | 0.003227 | +0.56% | 1.57x |
| 8 | XMR/USD | 44.703 | 394.36 | +0.62% | 1.20x |
| 9 | TRX/USD | 41.180 | 0.286189 | +0.00% | 3.52x |
| 10 | AKT/USD | 25.637 | 0.35 | +0.20% | 2.13x |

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

- Persisted scans: 5857; predictions: 56345; observations: 3537086.
- Matured sampled outcomes across 1/6/24/48h: 171598; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52622795071 · **Generation:** 5857 · **Legacy run:** 52622795071
**Main quote time:** 2026-12-29T22:03:29.305761+00:00 · **Legacy report time:** 2026-12-29T22:04:05.080284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 861.82 | 97.56 | +0.32% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.11399 | 94.17 | +0.70% | 0.38x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.05774 | 74.55 | -0.47% | 0.99x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | CAP/USD | 0.103638 | 66.87 | -0.16% | 2.08x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 5 | PEARL/USD | 1.3996 | 65.22 | -1.32% | 4.93x | MODERATE 63/100 | HIGH 65/100 | Do nothing |
| 6 | PENGU/USD | 0.003227 | 60.24 | +0.56% | 1.57x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | BASED/USD | 0.0612 | 58.21 | -0.66% | 0.58x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 8 | TRX/USD | 0.286189 | 56.20 | +0.00% | 3.52x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | XMR/USD | 394.36 | 49.83 | +0.62% | 1.20x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | AKT/USD | 0.35 | 37.96 | +0.20% | 2.13x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 860.69 | 94.79 | +0.32% | 1.49x | 46151 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
