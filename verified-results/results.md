# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T05:46:56.913490+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50587038285
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** adbc7f0dc0c4614492b47be9c9af2756d0c32112 (atomic ledger/results publication)
**Ledger generation:** 4753 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.558 | 83.227 | 67.803 | +3.44% | +0.08% | 3.11x | 8.8 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.2883 | 77.009 | 58.643 | +7.57% | +0.67% | 2.87x | 38.2 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.6219 | 63.346 | 28.124 | +0.73% | +4.04% | 21.82x | 21.8 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04643 | 60.127 | 62.503 | +4.38% | +0.41% | 0.56x | 15.1 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VET/USD | 0.00486 | 52.863 | 55.480 | +6.53% | +0.12% | 0.68x | 41.1 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | WEAK 31/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1136 | 46.388 | 46.552 | +2.99% | +0.09% | 0.94x | 17.6 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1573 | 43.972 | 40.882 | +2.28% | +0.83% | 0.89x | 12.7 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4706 | 24.543 | 32.144 | +0.55% | -0.57% | 0.52x | 15.7 | 2026-12-20T05:46:53.343876+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.803 | 29.558 | +0.08% | 3.11x |
| 2 | STRK/USD | 62.503 | 0.04643 | +0.41% | 0.56x |
| 3 | RIVER/USD | 58.643 | 1.2883 | +0.67% | 2.87x |
| 4 | VET/USD | 55.480 | 0.00486 | +0.12% | 0.68x |
| 5 | ARB/USD | 46.552 | 0.1136 | +0.09% | 0.94x |
| 6 | PONS/USD | 40.882 | 0.1573 | +0.83% | 0.89x |
| 7 | PEARL/USD | 32.144 | 1.4706 | -0.57% | 0.52x |
| 8 | PIEVERSE/USD | 28.124 | 3.6219 | +4.04% | 21.82x |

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

- Persisted scans: 4753; predictions: 46757; observations: 2872017.
- Matured sampled outcomes across 1/6/24/48h: 138089; gap abstentions: 45385. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50587038285 · **Generation:** 4753 · **Legacy run:** 50587038285
**Main quote time:** 2026-12-20T05:46:56.913490+00:00 · **Legacy report time:** 2026-12-20T05:47:27.051530+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.558 | 83.23 | +0.08% | 3.11x | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.2883 | 77.01 | +0.67% | 2.87x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.6219 | 63.35 | +4.04% | 21.82x | STRONG 87/100 | VERY_HIGH 82/100 | Watch |
| 4 | STRK/USD | 0.04643 | 60.13 | +0.41% | 0.56x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 5 | VET/USD | 0.00486 | 52.86 | +0.12% | 0.68x | WEAK 31/100 | EXTREME 100/100 | Do nothing |
| 6 | ARB/USD | 0.1136 | 46.39 | +0.09% | 0.94x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 7 | PONS/USD | 0.1573 | 43.97 | +0.83% | 0.89x | MODERATE 47/100 | VERY_HIGH 80/100 | Watch |
| 8 | PEARL/USD | 1.4706 | 24.54 | -0.57% | 0.52x | WEAK 12/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.617 | 84.91 | +0.08% | 3.11x | 7829 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.2883 | 81.14 | +0.67% | 2.87x | 3021 | STRONG 91/100 | VERY_HIGH 82/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.6471 | 57.58 | +4.04% | 21.82x | 3117 | STRONG 84/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** VVV/USD, RIVER/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
