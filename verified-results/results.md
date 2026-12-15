# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T19:49:50.576777+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49630915323
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9bc59ac4c824aeb101588a7f52f7e2959c0ac0f6 (atomic ledger/results publication)
**Ledger generation:** 4287 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.49 | 109.629 | 95.246 | +5.86% | -0.12% | 4.25x | 1.6 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 23.116 | 96.338 | 91.079 | +7.42% | +0.49% | 1.28x | 6.9 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09983 | 92.730 | 95.489 | +9.70% | -0.32% | 0.88x | 9.0 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 4 | LINK/USD | 7.14383 | 91.818 | 78.388 | +3.69% | -0.31% | 3.93x | 4.8 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3648 | 86.984 | 73.986 | +3.01% | -0.40% | 3.67x | 4.2 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CRV/USD | 0.12399 | 84.760 | 75.586 | +6.35% | -1.17% | 5.40x | 10.5 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | QNT/USD | 115.5 | 80.397 | 71.373 | +3.88% | -0.03% | 1.92x | 7.8 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 40.04 | 76.600 | 61.350 | +1.09% | +0.05% | 6.74x | 2.5 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.05956 | 76.567 | 73.639 | +9.26% | +0.42% | 1.08x | 20.2 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7756 | 69.064 | 67.159 | +6.32% | +0.05% | 1.16x | 18.2 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ETH/USD | 1407.96 | 65.120 | 67.309 | +1.76% | -0.25% | 0.90x | 0.1 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | STRK/USD | 0.04449 | 63.506 | 72.552 | +5.10% | -0.45% | 0.32x | 15.8 | 2026-12-15T19:49:43.003125+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.489 | 0.09983 | -0.32% | 0.88x |
| 2 | HYPE/USD | 95.246 | 64.49 | -0.12% | 4.25x |
| 3 | VVV/USD | 91.079 | 23.116 | +0.49% | 1.28x |
| 4 | LINK/USD | 78.388 | 7.14383 | -0.31% | 3.93x |
| 5 | CRV/USD | 75.586 | 0.12399 | -1.17% | 5.40x |
| 6 | NEAR/USD | 73.986 | 2.3648 | -0.40% | 3.67x |
| 7 | FARTCOIN/USD | 73.639 | 0.05956 | +0.42% | 1.08x |
| 8 | STRK/USD | 72.552 | 0.04449 | -0.45% | 0.32x |
| 9 | QNT/USD | 71.373 | 115.5 | -0.03% | 1.92x |
| 10 | ETH/USD | 67.309 | 1407.96 | -0.25% | 0.90x |
| 11 | TRUMP/USD | 67.159 | 0.7756 | +0.05% | 1.16x |
| 12 | LTC/USD | 61.350 | 40.04 | +0.05% | 6.74x |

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

- Persisted scans: 4287; predictions: 41356; observations: 2592499.
- Matured sampled outcomes across 1/6/24/48h: 122357; gap abstentions: 38263. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49630915323 · **Generation:** 4287 · **Legacy run:** 49630915323
**Main quote time:** 2026-12-15T19:49:50.576777+00:00 · **Legacy report time:** 2026-12-15T19:50:24.530575+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.49 | 109.63 | -0.12% | 4.25x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 23.116 | 96.34 | +0.49% | 1.28x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09983 | 92.73 | -0.32% | 0.88x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 4 | LINK/USD | 7.14383 | 91.82 | -0.31% | 3.93x | STRONG 76/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 2.3648 | 86.98 | -0.40% | 3.67x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | CRV/USD | 0.12399 | 84.76 | -1.17% | 5.40x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 7 | QNT/USD | 115.5 | 80.40 | -0.03% | 1.92x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 40.04 | 76.60 | +0.05% | 6.74x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | FARTCOIN/USD ⭐ | 0.05956 | 76.57 | +0.42% | 1.08x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 10 | TRUMP/USD | 0.7756 | 69.06 | +0.05% | 1.16x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 11 | ETH/USD | 1407.96 | 65.12 | -0.25% | 0.90x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | STRK/USD | 0.04449 | 63.51 | -0.45% | 0.32x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD ⭐ | 0.05923 | 76.52 | +0.15% | 1.21x | 2841 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
