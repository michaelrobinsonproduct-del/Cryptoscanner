# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T08:20:58.777059+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49242255747
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 759607dea9029d385830b3f806f07d1725a6c1c7 (atomic ledger/results publication)
**Ledger generation:** 4086 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02482 | 61.066 | 51.446 | +3.72% | -1.08% | 6.14x | 12.1 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0102 | 60.649 | 45.786 | +1.38% | -0.03% | 10.41x | 3.5 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1483.15 | 58.821 | 61.642 | +0.95% | -0.13% | 0.78x | 0.1 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | SOL/USD | 57.66 | 58.474 | 56.936 | +0.40% | -0.24% | 1.27x | 1.7 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CRO/USD | 0.0367 | 57.903 | 57.026 | +11.31% | +0.60% | 0.79x | 41.0 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 44/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | MON/USD | 0.00746 | 57.084 | 69.559 | +10.36% | -1.06% | 0.28x | 26.8 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.09467 | 49.630 | 49.889 | +1.85% | -0.56% | 1.25x | 7.4 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 35/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRX/USD | 0.277717 | 44.383 | 38.052 | +0.55% | +0.05% | 1.61x | 0.0 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003226 | 40.551 | 31.106 | +0.34% | -0.46% | 2.18x | 6.2 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 10 | LINK/USD | 7.28059 | 33.918 | 43.888 | +1.01% | -0.26% | 0.13x | 2.7 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TAO/USD | 148.7298 | 33.250 | 36.393 | +0.31% | -0.26% | 0.82x | 6.1 | 2026-12-14T08:20:52.804816+00:00 | Not calibrated | WEAK 22/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.559 | 0.00746 | -1.06% | 0.28x |
| 2 | ETH/USD | 61.642 | 1483.15 | -0.13% | 0.78x |
| 3 | CRO/USD | 57.026 | 0.0367 | +0.60% | 0.79x |
| 4 | SOL/USD | 56.936 | 57.66 | -0.24% | 1.27x |
| 5 | XDC/USD | 51.446 | 0.02482 | -1.08% | 6.14x |
| 6 | ALGO/USD | 49.889 | 0.09467 | -0.56% | 1.25x |
| 7 | UNI/USD | 45.786 | 4.0102 | -0.03% | 10.41x |
| 8 | LINK/USD | 43.888 | 7.28059 | -0.26% | 0.13x |
| 9 | TRX/USD | 38.052 | 0.277717 | +0.05% | 1.61x |
| 10 | TAO/USD | 36.393 | 148.7298 | -0.26% | 0.82x |
| 11 | PENGU/USD | 31.106 | 0.003226 | -0.46% | 2.18x |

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

- Persisted scans: 4086; predictions: 39229; observations: 2472128.
- Matured sampled outcomes across 1/6/24/48h: 116277; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49242255747 · **Generation:** 4086 · **Legacy run:** 49242255747
**Main quote time:** 2026-12-14T08:20:58.777059+00:00 · **Legacy report time:** 2026-12-14T08:21:38.249634+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02482 | 61.07 | -1.08% | 6.14x | MODERATE 56/100 | VERY_HIGH 83/100 | Watch |
| 2 | UNI/USD | 4.0102 | 60.65 | -0.03% | 10.41x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1483.15 | 58.82 | -0.13% | 0.78x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 4 | SOL/USD | 57.66 | 58.47 | -0.24% | 1.27x | WEAK 39/100 | HIGH 61/100 | Watch |
| 5 | CRO/USD | 0.0367 | 57.90 | +0.60% | 0.79x | WEAK 44/100 | EXTREME 89/100 | Do nothing |
| 6 | MON/USD | 0.00746 | 57.08 | -1.06% | 0.28x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 7 | ALGO/USD | 0.09467 | 49.63 | -0.56% | 1.25x | WEAK 35/100 | HIGH 61/100 | Watch |
| 8 | TRX/USD | 0.277717 | 44.38 | +0.05% | 1.61x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 9 | PENGU/USD | 0.003226 | 40.55 | -0.46% | 2.18x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 10 | LINK/USD | 7.28059 | 33.92 | -0.26% | 0.13x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TAO/USD | 148.7298 | 33.25 | -0.26% | 0.82x | WEAK 22/100 | HIGH 68/100 | Do nothing |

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
