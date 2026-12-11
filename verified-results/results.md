# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T15:43:03.929654+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48815092658
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b56ddb734b5515358ef657bd743835b1fe86fd1e (atomic ledger/results publication)
**Ledger generation:** 3807 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10223 | 101.206 | 89.745 | +5.87% | +1.76% | 1.27x | 12.7 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 37.88 | 89.858 | 88.298 | +5.13% | +0.75% | 0.78x | 5.3 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3341 | 75.581 | 74.000 | +9.94% | +0.09% | 1.11x | 24.0 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TON/USD | 0.782 | 71.088 | 62.798 | +5.25% | +0.13% | 1.76x | 12.8 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025405 | 70.928 | 69.431 | +9.46% | +0.61% | 0.84x | 13.0 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | XLM/USD | 0.120758 | 65.550 | 65.267 | +2.95% | +0.71% | 0.68x | 6.5 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AUD/USD | 0.65174 | 55.344 | 40.298 | +0.42% | +0.01% | 8.55x | 0.2 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XAUT/USD | 3678.9 | 53.792 | 38.356 | +0.60% | +0.09% | 5.87x | 0.3 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 9 | DOT/USD | 0.552 | 53.173 | 56.934 | +3.55% | +0.09% | 0.58x | 3.6 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | TRX/USD | 0.269223 | 47.966 | 43.284 | +0.35% | -0.10% | 1.52x | 1.2 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BILL/USD | 0.003856 | 46.679 | 56.724 | +4.78% | -1.13% | 0.56x | 15.6 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | WEAK 23/100 | EXTREME 98/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07 | 45.678 | 46.161 | +2.15% | +0.03% | 0.94x | 4.3 | 2026-12-11T15:42:55.770116+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.745 | 0.10223 | +1.76% | 1.27x |
| 2 | LTC/USD | 88.298 | 37.88 | +0.75% | 0.78x |
| 3 | GRASS/USD | 74.000 | 0.3341 | +0.09% | 1.11x |
| 4 | SENT/USD | 69.431 | 0.025405 | +0.61% | 0.84x |
| 5 | XLM/USD | 65.267 | 0.120758 | +0.71% | 0.68x |
| 6 | TON/USD | 62.798 | 0.782 | +0.13% | 1.76x |
| 7 | DOT/USD | 56.934 | 0.552 | +0.09% | 0.58x |
| 8 | BILL/USD | 56.724 | 0.003856 | -1.13% | 0.56x |
| 9 | CC/USD | 46.161 | 0.07 | +0.03% | 0.94x |
| 10 | TRX/USD | 43.284 | 0.269223 | -0.10% | 1.52x |
| 11 | AUD/USD | 40.298 | 0.65174 | +0.01% | 8.55x |
| 12 | XAUT/USD | 38.356 | 3678.9 | +0.09% | 5.87x |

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

- Persisted scans: 3807; predictions: 35935; observations: 2304339.
- Matured sampled outcomes across 1/6/24/48h: 102895; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 704 (sampled only; not a success-rate estimate).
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

**Writer:** 48815092658 · **Generation:** 3807 · **Legacy run:** 48815092658
**Main quote time:** 2026-12-11T15:43:03.929654+00:00 · **Legacy report time:** 2026-12-11T15:43:56.647446+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10223 | 101.21 | +1.76% | 1.27x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 37.88 | 89.86 | +0.75% | 0.78x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3341 | 75.58 | +0.09% | 1.11x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 4 | TON/USD ⭐ | 0.782 | 71.09 | +0.13% | 1.76x | STRONG 76/100 | HIGH 66/100 | Watch |
| 5 | SENT/USD | 0.025405 | 70.93 | +0.61% | 0.84x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 6 | XLM/USD | 0.120758 | 65.55 | +0.71% | 0.68x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | AUD/USD | 0.65174 | 55.34 | +0.01% | 8.55x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | XAUT/USD | 3678.9 | 53.79 | +0.09% | 5.87x | STRONG 72/100 | HIGH 60/100 | Watch |
| 9 | DOT/USD | 0.552 | 53.17 | +0.09% | 0.58x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 10 | TRX/USD | 0.269223 | 47.97 | -0.10% | 1.52x | WEAK 44/100 | HIGH 61/100 | Watch |
| 11 | BILL/USD | 0.003856 | 46.68 | -1.13% | 0.56x | WEAK 23/100 | EXTREME 98/100 | Do nothing |
| 12 | CC/USD | 0.07 | 45.68 | +0.03% | 0.94x | WEAK 43/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10279 | 92.69 | +1.76% | 1.27x | 17458 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3319 | 77.29 | +0.09% | 1.11x | 3311 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 3 | TON/USD ⭐ | 0.779 | 71.67 | +0.13% | 1.76x | 2250 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, GRASS/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
