# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T00:56:04.198812+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51696847931
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1049c2b68e865280a457a09e1dd359f508e28d46 (atomic ledger/results publication)
**Ledger generation:** 5328 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2582 | 63.942 | 56.994 | +0.60% | +0.25% | 1.57x | 4.4 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZBCN/USD | 0.001461 | 58.451 | 39.310 | +3.62% | +0.83% | 3.30x | 34.4 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003213 | 53.178 | 54.197 | +0.91% | -0.09% | 0.94x | 3.1 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.03654 | 49.469 | 51.568 | +0.63% | -0.19% | 0.89x | 2.7 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.083 | 44.117 | 39.316 | +0.61% | -0.07% | 1.52x | 1.2 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 6 | QNT/USD | 119.56 | 36.115 | 41.353 | +0.34% | +0.07% | 0.44x | 9.2 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.66742 | 36.070 | 34.688 | +1.40% | +0.35% | 0.96x | 34.5 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.623 | 34.885 | 39.468 | +1.55% | -0.08% | 0.58x | 15.2 | 2026-12-25T00:55:56.235073+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 56.994 | 2.2582 | +0.25% | 1.57x |
| 2 | PUMP/USD | 54.197 | 0.003213 | -0.09% | 0.94x |
| 3 | NIGHT/USD | 51.568 | 0.03654 | -0.19% | 0.89x |
| 4 | QNT/USD | 41.353 | 119.56 | +0.07% | 0.44x |
| 5 | LIGHTER/USD | 39.468 | 2.623 | -0.08% | 0.58x |
| 6 | CC/USD | 39.316 | 0.083 | -0.07% | 1.52x |
| 7 | ZBCN/USD | 39.310 | 0.001461 | +0.83% | 3.30x |
| 8 | DGAI/USD | 34.688 | 0.66742 | +0.35% | 0.96x |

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

- Persisted scans: 5328; predictions: 51650; observations: 3217594.
- Matured sampled outcomes across 1/6/24/48h: 153504; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51696847931 · **Generation:** 5328 · **Legacy run:** 51696847931
**Main quote time:** 2026-12-25T00:56:04.198812+00:00 · **Legacy report time:** 2026-12-25T00:56:30.774546+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2582 | 63.94 | +0.25% | 1.57x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 2 | ZBCN/USD ⭐ | 0.001461 | 58.45 | +0.83% | 3.30x | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 3 | PUMP/USD | 0.003213 | 53.18 | -0.09% | 0.94x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 4 | NIGHT/USD | 0.03654 | 49.47 | -0.19% | 0.89x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 5 | CC/USD | 0.083 | 44.12 | -0.07% | 1.52x | WEAK 42/100 | HIGH 66/100 | Watch |
| 6 | QNT/USD | 119.56 | 36.11 | +0.07% | 0.44x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 7 | DGAI/USD | 0.66742 | 36.07 | +0.35% | 0.96x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 8 | LIGHTER/USD | 2.623 | 34.88 | -0.08% | 0.58x | WEAK 17/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD ⭐ | 0.001461 | 76.60 | +0.83% | 3.30x | 2819 | STRONG 88/100 | EXTREME 89/100 | Do nothing |
| 2 | NEAR/USD ⭐ | 2.259 | 49.38 | +0.25% | 1.57x | 10499 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD | 0.1311 | 41.30 | +0.23% | 1.21x | 7016 | MODERATE 56/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, ZBCN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
