# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T08:48:14.114159+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52484312217
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2adc336746a77f54e5d220fecd74b18f882e15c8 (atomic ledger/results publication)
**Ledger generation:** 5779 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.568 | 87.843 | 86.287 | +5.04% | +0.75% | 0.78x | 8.0 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | KMNO/USD | 0.01924 | 85.332 | 73.619 | +9.50% | +2.05% | 1.15x | 5.2 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2368 | 60.194 | 62.027 | +1.39% | +0.86% | 0.39x | 5.4 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZAMA/USD | 0.03009 | 59.599 | 56.905 | +3.97% | +0.53% | 1.00x | 3.3 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ZRX/USD | 0.06696 | 59.445 | 66.264 | +10.40% | -0.09% | 0.36x | 22.4 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00041058 | 57.035 | 61.751 | +10.43% | +0.63% | 0.21x | 30.7 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.10895 | 53.035 | 56.968 | +2.19% | +0.93% | 0.14x | 10.1 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TRX/USD | 0.285655 | 52.016 | 40.818 | +0.48% | +0.02% | 2.11x | 0.2 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5597 | 49.599 | 56.278 | +0.67% | +0.48% | 0.09x | 1.8 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.124097 | 49.451 | 42.313 | +0.50% | +0.41% | 1.51x | 4.4 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LINK/USD | 7.64843 | 49.136 | 45.656 | +0.89% | +0.50% | 1.10x | 5.1 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CC/USD | 0.089 | 45.824 | 44.523 | +0.56% | +0.46% | 0.90x | 4.5 | 2026-12-29T08:48:05.246676+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 86.287 | 38.568 | +0.75% | 0.78x |
| 2 | KMNO/USD | 73.619 | 0.01924 | +2.05% | 1.15x |
| 3 | ZRX/USD | 66.264 | 0.06696 | -0.09% | 0.36x |
| 4 | NEAR/USD | 62.027 | 2.2368 | +0.86% | 0.39x |
| 5 | AKE/USD | 61.751 | 0.00041058 | +0.63% | 0.21x |
| 6 | ALGO/USD | 56.968 | 0.10895 | +0.93% | 0.14x |
| 7 | ZAMA/USD | 56.905 | 0.03009 | +0.53% | 1.00x |
| 8 | SUI/USD | 56.278 | 0.5597 | +0.48% | 0.09x |
| 9 | LINK/USD | 45.656 | 7.64843 | +0.50% | 1.10x |
| 10 | CC/USD | 44.523 | 0.089 | +0.46% | 0.90x |
| 11 | ADA/USD | 42.313 | 0.124097 | +0.41% | 1.51x |
| 12 | TRX/USD | 40.818 | 0.285655 | +0.02% | 2.11x |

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

- Persisted scans: 5779; predictions: 55440; observations: 3489915.
- Matured sampled outcomes across 1/6/24/48h: 168825; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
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

**Writer:** 52484312217 · **Generation:** 5779 · **Legacy run:** 52484312217
**Main quote time:** 2026-12-29T08:48:14.114159+00:00 · **Legacy report time:** 2026-12-29T08:48:56.032889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.568 | 87.84 | +0.75% | 0.78x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | KMNO/USD ⭐ | 0.01924 | 85.33 | +2.05% | 1.15x | STRONG 88/100 | VERY_HIGH 74/100 | Watch |
| 3 | NEAR/USD | 2.2368 | 60.19 | +0.86% | 0.39x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZAMA/USD ⭐ | 0.03009 | 59.60 | +0.53% | 1.00x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 5 | ZRX/USD | 0.06696 | 59.44 | -0.09% | 0.36x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 6 | AKE/USD | 0.00041058 | 57.03 | +0.63% | 0.21x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 7 | ALGO/USD | 0.10895 | 53.04 | +0.93% | 0.14x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 8 | TRX/USD | 0.285655 | 52.02 | +0.02% | 2.11x | STRONG 71/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD | 0.5597 | 49.60 | +0.48% | 0.09x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.124097 | 49.45 | +0.41% | 1.51x | STRONG 70/100 | HIGH 55/100 | Watch |
| 11 | LINK/USD | 7.64843 | 49.14 | +0.50% | 1.10x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 12 | CC/USD | 0.089 | 45.82 | +0.46% | 0.90x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KMNO/USD ⭐ | 0.01922 | 82.05 | +2.05% | 1.15x | 3383 | STRONG 86/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZAMA/USD ⭐ | 0.03009 | 68.41 | +0.53% | 1.00x | 1237 | STRONG 79/100 | VERY_HIGH 74/100 | Watch |
| 3 | GBP/USD | 1.27917 | 55.38 | +0.06% | 1.57x | 18683 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** KMNO/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
