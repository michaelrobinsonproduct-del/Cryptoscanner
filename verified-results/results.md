# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T19:54:21.362120+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48146612801
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fd4eac89f4d73074660937246f9a03a68dd5e0e2 (atomic ledger/results publication)
**Ledger generation:** 3446 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.3045 | 92.753 | 73.270 | +10.53% | +1.52% | 2.19x | 9.9 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | SENT/USD | 0.024377 | 89.297 | 72.795 | +9.37% | +1.00% | 2.15x | 5.7 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 338.96 | 88.544 | 94.690 | +7.32% | +0.31% | 0.23x | 10.6 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.758e-06 | 77.217 | 77.306 | +4.68% | +0.83% | 0.57x | 5.3 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 59.53 | 75.192 | 74.521 | +3.03% | +0.59% | 0.77x | 3.4 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | AAVE/USD | 90.77 | 74.567 | 81.348 | +6.94% | +0.34% | 0.15x | 7.7 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 763.47 | 73.349 | 74.744 | +3.22% | +0.63% | 0.55x | 5.6 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STBL/USD | 0.01554 | 71.873 | 68.000 | +11.72% | +1.01% | 0.88x | 16.7 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5915 | 70.613 | 53.745 | +0.48% | +0.37% | 2.56x | 3.4 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | LTC/USD | 35.26 | 69.478 | 58.178 | +0.66% | +0.40% | 1.93x | 2.8 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SOL/USD | 60.15 | 63.863 | 66.605 | +1.78% | +0.18% | 0.63x | 1.7 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 47607.4 | 62.124 | 58.052 | +0.44% | +0.60% | 1.11x | 0.0 | 2026-12-08T19:54:11.760667+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.690 | 338.96 | +0.31% | 0.23x |
| 2 | AAVE/USD | 81.348 | 90.77 | +0.34% | 0.15x |
| 3 | PEPE/USD | 77.306 | 3.758e-06 | +0.83% | 0.57x |
| 4 | ZEC/USD | 74.744 | 763.47 | +0.63% | 0.55x |
| 5 | HYPE/USD | 74.521 | 59.53 | +0.59% | 0.77x |
| 6 | ANTS/USD | 73.270 | 0.3045 | +1.52% | 2.19x |
| 7 | SENT/USD | 72.795 | 0.024377 | +1.00% | 2.15x |
| 8 | STBL/USD | 68.000 | 0.01554 | +1.01% | 0.88x |
| 9 | SOL/USD | 66.605 | 60.15 | +0.18% | 0.63x |
| 10 | LTC/USD | 58.178 | 35.26 | +0.40% | 1.93x |
| 11 | XBT/USD | 58.052 | 47607.4 | +0.60% | 1.11x |
| 12 | SUI/USD | 53.745 | 0.5915 | +0.37% | 2.56x |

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

- Persisted scans: 3446; predictions: 32272; observations: 2089637.
- Matured sampled outcomes across 1/6/24/48h: 91831; gap abstentions: 34818. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48146612801 · **Generation:** 3446 · **Legacy run:** 48146612801
**Main quote time:** 2026-12-08T19:54:21.362120+00:00 · **Legacy report time:** 2026-12-08T19:54:56.178632+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3045 | 92.75 | +1.52% | 2.19x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.024377 | 89.30 | +1.00% | 2.15x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | XMR/USD | 338.96 | 88.54 | +0.31% | 0.23x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 4 | PEPE/USD | 3.758e-06 | 77.22 | +0.83% | 0.57x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 59.53 | 75.19 | +0.59% | 0.77x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | AAVE/USD | 90.77 | 74.57 | +0.34% | 0.15x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 763.47 | 73.35 | +0.63% | 0.55x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | STBL/USD | 0.01554 | 71.87 | +1.01% | 0.88x | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |
| 9 | SUI/USD | 0.5915 | 70.61 | +0.37% | 2.56x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 10 | LTC/USD | 35.26 | 69.48 | +0.40% | 1.93x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | SOL/USD | 60.15 | 63.86 | +0.18% | 0.63x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 47607.4 | 62.12 | +0.60% | 1.11x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3045 | 81.23 | +1.52% | 2.19x | 10793 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.024457 | 78.27 | +1.00% | 2.15x | 3615 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ANTS/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
