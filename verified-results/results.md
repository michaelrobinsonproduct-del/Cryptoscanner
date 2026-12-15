# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T16:29:27.805260+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49588808371
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8554dec47589be66bea84ca73af028721dcc8eae (atomic ledger/results publication)
**Ledger generation:** 4267 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09884 | 91.056 | 96.459 | +8.62% | -0.20% | 0.56x | 7.1 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 22.454 | 86.838 | 77.040 | +4.34% | +2.19% | 0.89x | 3.1 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.55 | 77.891 | 60.613 | +1.03% | +0.65% | 2.40x | 3.3 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | INJ/USD | 4.747 | 73.341 | 57.814 | +2.68% | +0.11% | 2.64x | 4.2 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5738 | 72.150 | 73.348 | +8.22% | +1.35% | 0.20x | 15.9 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | ADA/USD | 0.121091 | 65.376 | 64.616 | +2.88% | +0.75% | 0.70x | 6.0 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | QNT/USD | 114.82 | 63.639 | 67.446 | +3.26% | +0.41% | 0.41x | 6.1 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STRK/USD | 0.04432 | 62.715 | 65.430 | +4.70% | +0.63% | 0.41x | 26.9 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | CC/USD | 0.07262 | 62.009 | 60.215 | +3.82% | +0.39% | 0.99x | 11.0 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LINK/USD | 6.95166 | 59.089 | 59.573 | +0.90% | +0.04% | 0.93x | 3.4 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 11 | FHE/USD | 0.02016 | 58.739 | 61.514 | +10.95% | +0.95% | 0.25x | 29.8 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | VELO/USD | 0.002004 | 58.443 | 66.455 | +11.02% | +0.25% | 0.07x | 20.0 | 2026-12-15T16:29:20.879739+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.459 | 0.09884 | -0.20% | 0.56x |
| 2 | VVV/USD | 77.040 | 22.454 | +2.19% | 0.89x |
| 3 | PEARL/USD | 73.348 | 1.5738 | +1.35% | 0.20x |
| 4 | QNT/USD | 67.446 | 114.82 | +0.41% | 0.41x |
| 5 | VELO/USD | 66.455 | 0.002004 | +0.25% | 0.07x |
| 6 | STRK/USD | 65.430 | 0.04432 | +0.63% | 0.41x |
| 7 | ADA/USD | 64.616 | 0.121091 | +0.75% | 0.70x |
| 8 | FHE/USD | 61.514 | 0.02016 | +0.95% | 0.25x |
| 9 | HYPE/USD | 60.613 | 61.55 | +0.65% | 2.40x |
| 10 | CC/USD | 60.215 | 0.07262 | +0.39% | 0.99x |
| 11 | LINK/USD | 59.573 | 6.95166 | +0.04% | 0.93x |
| 12 | INJ/USD | 57.814 | 4.747 | +0.11% | 2.64x |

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

- Persisted scans: 4267; predictions: 41116; observations: 2580619.
- Matured sampled outcomes across 1/6/24/48h: 121901; gap abstentions: 37859. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49588808371 · **Generation:** 4267 · **Legacy run:** 49588808371
**Main quote time:** 2026-12-15T16:29:27.805260+00:00 · **Legacy report time:** 2026-12-15T16:29:56.220422+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09884 | 91.06 | -0.20% | 0.56x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 22.454 | 86.84 | +2.19% | 0.89x | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 61.55 | 77.89 | +0.65% | 2.40x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | INJ/USD | 4.747 | 73.34 | +0.11% | 2.64x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | PEARL/USD | 1.5738 | 72.15 | +1.35% | 0.20x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 6 | ADA/USD | 0.121091 | 65.38 | +0.75% | 0.70x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | QNT/USD | 114.82 | 63.64 | +0.41% | 0.41x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | STRK/USD | 0.04432 | 62.72 | +0.63% | 0.41x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 9 | CC/USD | 0.07262 | 62.01 | +0.39% | 0.99x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 10 | LINK/USD | 6.95166 | 59.09 | +0.04% | 0.93x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 11 | FHE/USD | 0.02016 | 58.74 | +0.95% | 0.25x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 12 | VELO/USD | 0.002004 | 58.44 | +0.25% | 0.07x | MODERATE 54/100 | EXTREME 88/100 | Do nothing |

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
