# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T23:54:41.122562+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49935349594
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2951f95abf83ac0549633d56bb4675b5a0108361 (atomic ledger/results publication)
**Ledger generation:** 4435 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 653.37 | 117.015 | 94.272 | +5.89% | +1.80% | 2.37x | 4.0 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.699 | 109.830 | 89.606 | +7.30% | +1.04% | 2.79x | 7.7 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.627e-06 | 94.309 | 76.540 | +4.92% | +0.55% | 10.41x | 5.5 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 151.0029 | 85.599 | 83.606 | +4.57% | +0.69% | 0.85x | 6.7 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1021 | 84.418 | 81.769 | +5.91% | +0.99% | 0.77x | 9.8 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 6 | FARTCOIN/USD | 0.06295 | 82.353 | 79.709 | +8.24% | +1.00% | 0.77x | 9.5 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.57 | 78.852 | 71.592 | +2.48% | +0.51% | 1.47x | 1.6 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AKT/USD | 0.3658 | 65.566 | 63.010 | +4.78% | -0.30% | 1.41x | 5.5 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 9 | UNI/USD | 3.841 | 63.358 | 45.231 | +1.21% | +0.63% | 7.00x | 3.1 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 6.94193 | 59.089 | 42.088 | +0.28% | +0.40% | 2.88x | 3.3 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 11 | INJ/USD | 4.731 | 57.638 | 40.199 | +1.18% | +0.49% | 5.71x | 6.3 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.672 | 54.497 | 60.702 | +3.32% | +0.41% | 0.18x | 5.3 | 2026-12-16T23:54:34.166926+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.272 | 653.37 | +1.80% | 2.37x |
| 2 | VVV/USD | 89.606 | 24.699 | +1.04% | 2.79x |
| 3 | TAO/USD | 83.606 | 151.0029 | +0.69% | 0.85x |
| 4 | ENA/USD | 81.769 | 0.1021 | +0.99% | 0.77x |
| 5 | FARTCOIN/USD | 79.709 | 0.06295 | +1.00% | 0.77x |
| 6 | PEPE/USD | 76.540 | 3.627e-06 | +0.55% | 10.41x |
| 7 | HYPE/USD | 71.592 | 63.57 | +0.51% | 1.47x |
| 8 | AKT/USD | 63.010 | 0.3658 | -0.30% | 1.41x |
| 9 | AVAX/USD | 60.702 | 5.672 | +0.41% | 0.18x |
| 10 | UNI/USD | 45.231 | 3.841 | +0.63% | 7.00x |
| 11 | LINK/USD | 42.088 | 6.94193 | +0.40% | 2.88x |
| 12 | INJ/USD | 40.199 | 4.731 | +0.49% | 5.71x |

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

- Persisted scans: 4435; predictions: 43101; observations: 2681088.
- Matured sampled outcomes across 1/6/24/48h: 126936; gap abstentions: 40466. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49935349594 · **Generation:** 4435 · **Legacy run:** 49935349594
**Main quote time:** 2026-12-16T23:54:41.122562+00:00 · **Legacy report time:** 2026-12-16T23:55:06.478145+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 653.37 | 117.02 | +1.80% | 2.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.699 | 109.83 | +1.04% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD | 3.627e-06 | 94.31 | +0.55% | 10.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 151.0029 | 85.60 | +0.69% | 0.85x | STRONG 73/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD | 0.1021 | 84.42 | +0.99% | 0.77x | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | FARTCOIN/USD | 0.06295 | 82.35 | +1.00% | 0.77x | STRONG 71/100 | HIGH 62/100 | Watch |
| 7 | HYPE/USD ⭐ | 63.57 | 78.85 | +0.51% | 1.47x | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | AKT/USD | 0.3658 | 65.57 | -0.30% | 1.41x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 9 | UNI/USD | 3.841 | 63.36 | +0.63% | 7.00x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 6.94193 | 59.09 | +0.40% | 2.88x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | INJ/USD | 4.731 | 57.64 | +0.49% | 5.71x | STRONG 84/100 | HIGH 60/100 | Watch |
| 12 | AVAX/USD | 5.672 | 54.50 | +0.41% | 0.18x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 653.39 | 94.36 | +1.00% | 2.59x | 26174 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.699 | 91.09 | +0.67% | 4.24x | 10889 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD | 0.002415 | 84.90 | +1.00% | 7.34x | 3006 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 63.58 | 84.30 | +0.65% | 2.66x | 14800 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, VVV/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
