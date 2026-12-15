# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T11:49:22.276861+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49532309107
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5dceef5475c8d4791bdf77703f196d11c5a07f32 (atomic ledger/results publication)
**Ledger generation:** 4239 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09669 | 101.854 | 86.809 | +6.25% | +0.99% | 2.01x | 12.4 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03635 | 88.485 | 86.746 | +5.64% | +1.19% | 0.58x | 5.5 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.18 | 77.046 | 57.170 | +0.43% | +0.98% | 2.60x | 1.6 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.1038 | 69.497 | 69.140 | +4.32% | +0.97% | 0.55x | 9.6 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | UNI/USD | 3.8305 | 66.309 | 47.955 | +0.99% | +0.67% | 5.75x | 4.2 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3096 | 66.282 | 57.538 | +0.61% | +0.14% | 1.80x | 3.5 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75043 | 63.359 | 59.676 | +0.68% | +0.21% | 1.26x | 0.1 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CC/USD | 0.07319 | 63.319 | 68.550 | +4.63% | -0.04% | 0.50x | 2.7 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SAPIEN/USD | 0.04072 | 62.247 | 69.902 | +5.99% | -0.46% | 0.47x | 7.4 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | MON/USD | 0.00761 | 59.114 | 60.480 | +4.68% | -0.52% | 1.13x | 26.4 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3683.1 | 57.752 | 42.670 | +0.99% | +0.02% | 8.97x | 0.3 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 12 | TAO/USD | 145.7964 | 54.006 | 59.059 | +1.01% | +0.09% | 0.45x | 6.1 | 2026-12-15T11:49:15.660300+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.809 | 0.09669 | +0.99% | 2.01x |
| 2 | NIGHT/USD | 86.746 | 0.03635 | +1.19% | 0.58x |
| 3 | SAPIEN/USD | 69.902 | 0.04072 | -0.46% | 0.47x |
| 4 | ENA/USD | 69.140 | 0.1038 | +0.97% | 0.55x |
| 5 | CC/USD | 68.550 | 0.07319 | -0.04% | 0.50x |
| 6 | MON/USD | 60.480 | 0.00761 | -0.52% | 1.13x |
| 7 | XRP/USD | 59.676 | 0.75043 | +0.21% | 1.26x |
| 8 | TAO/USD | 59.059 | 145.7964 | +0.09% | 0.45x |
| 9 | NEAR/USD | 57.538 | 2.3096 | +0.14% | 1.80x |
| 10 | HYPE/USD | 57.170 | 61.18 | +0.98% | 2.60x |
| 11 | UNI/USD | 47.955 | 3.8305 | +0.67% | 5.75x |
| 12 | XAUT/USD | 42.670 | 3683.1 | +0.02% | 8.97x |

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

- Persisted scans: 4239; predictions: 40780; observations: 2564087.
- Matured sampled outcomes across 1/6/24/48h: 121565; gap abstentions: 37075. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49532309107 · **Generation:** 4239 · **Legacy run:** 49532309107
**Main quote time:** 2026-12-15T11:49:22.276861+00:00 · **Legacy report time:** 2026-12-15T11:49:49.155976+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09669 | 101.85 | +0.99% | 2.01x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03635 | 88.48 | +1.19% | 0.58x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 61.18 | 77.05 | +0.98% | 2.60x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD | 0.1038 | 69.50 | +0.97% | 0.55x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | UNI/USD | 3.8305 | 66.31 | +0.67% | 5.75x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.3096 | 66.28 | +0.14% | 1.80x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.75043 | 63.36 | +0.21% | 1.26x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 8 | CC/USD | 0.07319 | 63.32 | -0.04% | 0.50x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | SAPIEN/USD | 0.04072 | 62.25 | -0.46% | 0.47x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 10 | MON/USD | 0.00761 | 59.11 | -0.52% | 1.13x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | XAUT/USD | 3683.1 | 57.75 | +0.02% | 8.97x | STRONG 74/100 | HIGH 60/100 | Watch |
| 12 | TAO/USD | 145.7964 | 54.01 | +0.09% | 0.45x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.097 | 89.16 | +0.99% | 2.01x | 8563 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
