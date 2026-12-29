# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T13:32:43.561701+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52530972201
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eb144b2574fc7f431dabdc6b84200699087092ad (atomic ledger/results publication)
**Ledger generation:** 5808 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09427 | 90.353 | 90.037 | +6.52% | +0.15% | 0.96x | 2.1 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 38.49 | 74.628 | 83.622 | +4.83% | -0.58% | 0.39x | 10.4 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2298 | 74.621 | 60.246 | +1.07% | -0.12% | 6.93x | 4.5 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05661 | 63.052 | 58.482 | +3.87% | -2.09% | 16.07x | 15.9 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10838 | 57.026 | 52.924 | +1.66% | -0.41% | 1.61x | 7.4 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 820.08 | 52.485 | 55.355 | +0.37% | +0.25% | 0.59x | 4.5 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRX/USD | 0.286022 | 49.693 | 40.655 | +0.61% | +0.04% | 1.89x | 2.4 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 39.95 | 48.488 | 56.033 | +0.33% | -0.05% | 0.27x | 2.5 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | OP/USD | 0.06217 | 45.319 | 44.642 | +2.37% | +0.00% | 1.07x | 6.5 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.764e-06 | 43.575 | 35.750 | +0.27% | -0.05% | 1.81x | 5.3 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.00328 | 43.039 | 56.486 | +3.44% | -1.65% | 0.48x | 6.1 | 2026-12-29T13:32:34.208791+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 90.037 | 0.09427 | +0.15% | 0.96x |
| 2 | VVV/USD | 83.622 | 38.49 | -0.58% | 0.39x |
| 3 | NEAR/USD | 60.246 | 2.2298 | -0.12% | 6.93x |
| 4 | STRK/USD | 58.482 | 0.05661 | -2.09% | 16.07x |
| 5 | PENGU/USD | 56.486 | 0.00328 | -1.65% | 0.48x |
| 6 | LTC/USD | 56.033 | 39.95 | -0.05% | 0.27x |
| 7 | ZEC/USD | 55.355 | 820.08 | +0.25% | 0.59x |
| 8 | ALGO/USD | 52.924 | 0.10838 | -0.41% | 1.61x |
| 9 | OP/USD | 44.642 | 0.06217 | +0.00% | 1.07x |
| 10 | TRX/USD | 40.655 | 0.286022 | +0.04% | 1.89x |
| 11 | PEPE/USD | 35.750 | 3.764e-06 | -0.05% | 1.81x |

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

- Persisted scans: 5808; predictions: 55777; observations: 3507457.
- Matured sampled outcomes across 1/6/24/48h: 169755; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52530972201 · **Generation:** 5808 · **Legacy run:** 52530972201
**Main quote time:** 2026-12-29T13:32:43.561701+00:00 · **Legacy report time:** 2026-12-29T13:33:13.327604+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09427 | 90.35 | +0.15% | 0.96x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD | 38.49 | 74.63 | -0.58% | 0.39x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 3 | NEAR/USD | 2.2298 | 74.62 | -0.12% | 6.93x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.05661 | 63.05 | -2.09% | 16.07x | MODERATE 57/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | ALGO/USD | 0.10838 | 57.03 | -0.41% | 1.61x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 820.08 | 52.48 | +0.25% | 0.59x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRX/USD | 0.286022 | 49.69 | +0.04% | 1.89x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 39.95 | 48.49 | -0.05% | 0.27x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | OP/USD | 0.06217 | 45.32 | +0.00% | 1.07x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 10 | PEPE/USD | 3.764e-06 | 43.57 | -0.05% | 1.81x | WEAK 42/100 | HIGH 66/100 | Watch |
| 11 | PENGU/USD | 0.00328 | 43.04 | -1.65% | 0.48x | WEAK 27/100 | EXTREME 85/100 | Do nothing |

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
