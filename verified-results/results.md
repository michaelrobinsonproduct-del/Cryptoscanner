# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T07:42:40.794901+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51002346988
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9588ee7d0a5ee537ce3e5259b4e9b9c563bdd558 (atomic ledger/results publication)
**Ledger generation:** 4988 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.257 | 71.138 | 55.368 | +0.51% | +0.15% | 3.15x | 4.8 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15187 | 70.879 | 68.932 | +2.84% | -1.91% | 2.15x | 11.9 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | PROS/USD | 0.6787 | 51.680 | 36.680 | +1.92% | +0.00% | 3.04x | 16.2 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | CC/USD | 0.08193 | 47.193 | 49.175 | +2.08% | +0.06% | 0.77x | 3.7 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 5 | FET/USD | 0.081 | 45.844 | 40.723 | +2.53% | -0.85% | 1.94x | 24.7 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4454 | 37.781 | 36.325 | +1.85% | +0.08% | 1.11x | 24.2 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | DCR/USD | 7.425 | 36.478 | 39.035 | +1.71% | -0.04% | 0.76x | 9.4 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | WLD/USD | 0.241 | 33.066 | 35.237 | +0.79% | -0.04% | 0.80x | 12.5 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.097493 | 29.547 | 25.142 | +2.08% | +0.30% | 1.29x | 42.5 | 2026-12-22T07:42:35.670878+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 68.932 | 0.15187 | -1.91% | 2.15x |
| 2 | VVV/USD | 55.368 | 29.257 | +0.15% | 3.15x |
| 3 | CC/USD | 49.175 | 0.08193 | +0.06% | 0.77x |
| 4 | FET/USD | 40.723 | 0.081 | -0.85% | 1.94x |
| 5 | DCR/USD | 39.035 | 7.425 | -0.04% | 0.76x |
| 6 | PROS/USD | 36.680 | 0.6787 | +0.00% | 3.04x |
| 7 | PEARL/USD | 36.325 | 1.4454 | +0.08% | 1.11x |
| 8 | WLD/USD | 35.237 | 0.241 | -0.04% | 0.80x |
| 9 | CAP/USD | 25.142 | 0.097493 | +0.30% | 1.29x |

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

- Persisted scans: 4988; predictions: 48541; observations: 3013865.
- Matured sampled outcomes across 1/6/24/48h: 142314; gap abstentions: 48682. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51002346988 · **Generation:** 4988 · **Legacy run:** 51002346988
**Main quote time:** 2026-12-22T07:42:40.794901+00:00 · **Legacy report time:** 2026-12-22T07:43:23.096336+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.257 | 71.14 | +0.15% | 3.15x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ONDO/USD | 0.15187 | 70.88 | -1.91% | 2.15x | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | PROS/USD | 0.6787 | 51.68 | +0.00% | 3.04x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 4 | CC/USD | 0.08193 | 47.19 | +0.06% | 0.77x | WEAK 44/100 | HIGH 67/100 | Watch |
| 5 | FET/USD | 0.081 | 45.84 | -0.85% | 1.94x | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | PEARL/USD ⭐ | 1.4454 | 37.78 | +0.08% | 1.11x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 7 | DCR/USD | 7.425 | 36.48 | -0.04% | 0.76x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | WLD/USD | 0.241 | 33.07 | -0.04% | 0.80x | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | CAP/USD ⭐ | 0.097493 | 29.55 | +0.30% | 1.29x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.09754 | 50.69 | +0.30% | 1.29x | 3637 | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD ⭐ | 29.253 | 50.24 | +0.15% | 3.15x | 8193 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4474 | 49.88 | +0.08% | 1.11x | 5301 | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** VVV/USD, PEARL/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
