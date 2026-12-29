# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T12:24:02.348223+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52519144335
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 32f02d76ebd82f955a1f3be57d26b3923552bdee (atomic ledger/results publication)
**Ledger generation:** 5801 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.0957 | 90.715 | 88.401 | +8.14% | -0.90% | 1.68x | 6.3 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003445 | 86.325 | 71.609 | +8.64% | +0.71% | 2.12x | 14.5 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.2369 | 78.558 | 62.953 | +1.39% | +0.12% | 3.21x | 3.6 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 38.072 | 70.017 | 77.306 | +3.69% | -0.11% | 0.33x | 7.1 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ZEREBRO/USD | 0.0219 | 58.668 | 53.296 | +4.83% | -1.93% | 2.76x | 22.8 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00038979 | 52.239 | 54.017 | +4.84% | -0.28% | 0.96x | 23.8 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 21/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.10846 | 44.694 | 52.626 | +1.74% | -0.64% | 0.53x | 8.3 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PROS/USD | 0.5807 | 43.412 | 49.642 | +3.07% | -0.05% | 0.40x | 5.2 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.02958 | 38.178 | 43.295 | +2.21% | +0.00% | 0.49x | 6.8 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TRX/USD | 0.286148 | 33.699 | 42.066 | +0.65% | -0.09% | 0.21x | 1.0 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AKT/USD | 0.3519 | 25.207 | 32.283 | +0.98% | -0.37% | 0.48x | 11.4 | 2026-12-29T12:23:55.742725+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.401 | 0.0957 | -0.90% | 1.68x |
| 2 | VVV/USD | 77.306 | 38.072 | -0.11% | 0.33x |
| 3 | PENGU/USD | 71.609 | 0.003445 | +0.71% | 2.12x |
| 4 | NEAR/USD | 62.953 | 2.2369 | +0.12% | 3.21x |
| 5 | AKE/USD | 54.017 | 0.00038979 | -0.28% | 0.96x |
| 6 | ZEREBRO/USD | 53.296 | 0.0219 | -1.93% | 2.76x |
| 7 | ALGO/USD | 52.626 | 0.10846 | -0.64% | 0.53x |
| 8 | PROS/USD | 49.642 | 0.5807 | -0.05% | 0.40x |
| 9 | ZAMA/USD | 43.295 | 0.02958 | +0.00% | 0.49x |
| 10 | TRX/USD | 42.066 | 0.286148 | -0.09% | 0.21x |
| 11 | AKT/USD | 32.283 | 0.3519 | -0.37% | 0.48x |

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

- Persisted scans: 5801; predictions: 55697; observations: 3503224.
- Matured sampled outcomes across 1/6/24/48h: 169522; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52519144335 · **Generation:** 5801 · **Legacy run:** 52519144335
**Main quote time:** 2026-12-29T12:24:02.348223+00:00 · **Legacy report time:** 2026-12-29T12:24:36.326524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.0957 | 90.72 | -0.90% | 1.68x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003445 | 86.32 | +0.71% | 2.12x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.2369 | 78.56 | +0.12% | 3.21x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 38.072 | 70.02 | -0.11% | 0.33x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | ZEREBRO/USD | 0.0219 | 58.67 | -1.93% | 2.76x | MODERATE 49/100 | EXTREME 89/100 | Do nothing |
| 6 | AKE/USD | 0.00038979 | 52.24 | -0.28% | 0.96x | WEAK 21/100 | EXTREME 85/100 | Do nothing |
| 7 | ALGO/USD | 0.10846 | 44.69 | -0.64% | 0.53x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PROS/USD | 0.5807 | 43.41 | -0.05% | 0.40x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 9 | ZAMA/USD | 0.02958 | 38.18 | +0.00% | 0.49x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 10 | TRX/USD | 0.286148 | 33.70 | -0.09% | 0.21x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AKT/USD | 0.3519 | 25.21 | -0.37% | 0.48x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003454 | 78.93 | +0.71% | 2.12x | 2815 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2344 | 66.74 | +0.12% | 3.21x | 12017 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
