# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T18:07:08.194767+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53012905380
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ca0590e3f223e405d95e4e49b98de9017a56721 (atomic ledger/results publication)
**Ledger generation:** 6074 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.64 | 86.135 | 90.990 | +5.24% | -0.29% | 0.66x | 1.4 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 1016.94 | 76.339 | 84.605 | +4.48% | -0.08% | 0.21x | 3.4 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003623 | 74.538 | 73.724 | +4.05% | +0.75% | 0.71x | 11.0 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | QNT/USD | 113.81 | 59.470 | 46.066 | +0.40% | +0.55% | 2.07x | 0.9 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.01723 | 57.666 | 37.987 | +2.13% | +0.94% | 11.81x | 17.4 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 6 | STRK/USD | 0.07472 | 49.398 | 57.052 | +1.54% | -0.62% | 0.55x | 17.4 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | PAXG/USD | 3555.49 | 47.070 | 51.090 | +1.38% | +0.16% | 0.52x | 1.6 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ACU/USD | 0.108 | 43.644 | 43.946 | +2.76% | -3.06% | 9.89x | 18.5 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4403 | 43.335 | 38.876 | +0.45% | +0.50% | 1.20x | 0.7 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ATOM/USD | 0.9426 | 41.876 | 45.572 | +2.93% | -0.32% | 0.79x | 14.8 | 2026-12-31T18:07:01.074525+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 90.990 | 69.64 | -0.29% | 0.66x |
| 2 | ZEC/USD | 84.605 | 1016.94 | -0.08% | 0.21x |
| 3 | PUMP/USD | 73.724 | 0.003623 | +0.75% | 0.71x |
| 4 | STRK/USD | 57.052 | 0.07472 | -0.62% | 0.55x |
| 5 | PAXG/USD | 51.090 | 3555.49 | +0.16% | 0.52x |
| 6 | QNT/USD | 46.066 | 113.81 | +0.55% | 2.07x |
| 7 | ATOM/USD | 45.572 | 0.9426 | -0.32% | 0.79x |
| 8 | ACU/USD | 43.946 | 0.108 | -3.06% | 9.89x |
| 9 | PEARL/USD | 38.876 | 1.4403 | +0.50% | 1.20x |
| 10 | FIGHT/USD | 37.987 | 0.01723 | +0.94% | 11.81x |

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

- Persisted scans: 6074; predictions: 58900; observations: 3668317.
- Matured sampled outcomes across 1/6/24/48h: 181615; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1288 (sampled only; not a success-rate estimate).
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

**Writer:** 53012905380 · **Generation:** 6074 · **Legacy run:** 53012905380
**Main quote time:** 2026-12-31T18:07:08.194767+00:00 · **Legacy report time:** 2026-12-31T18:07:45.861951+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.64 | 86.14 | -0.29% | 0.66x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 1016.94 | 76.34 | -0.08% | 0.21x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | PUMP/USD | 0.003623 | 74.54 | +0.75% | 0.71x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | QNT/USD | 113.81 | 59.47 | +0.55% | 2.07x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | FIGHT/USD | 0.01723 | 57.67 | +0.94% | 11.81x | STRONG 79/100 | HIGH 66/100 | Watch |
| 6 | STRK/USD | 0.07472 | 49.40 | -0.62% | 0.55x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | PAXG/USD | 3555.49 | 47.07 | +0.16% | 0.52x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | ACU/USD | 0.108 | 43.64 | -3.06% | 9.89x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD ⭐ | 1.4403 | 43.33 | +0.50% | 1.20x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 10 | ATOM/USD | 0.9426 | 41.88 | -0.32% | 0.79x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4403 | 46.96 | +0.50% | 1.20x | 9069 | MODERATE 68/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
