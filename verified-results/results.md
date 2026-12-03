# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T19:14:30.113420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47181864854
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8565bc8107991e6ce7915c17fb296313d94e429c (atomic ledger/results publication)
**Ledger generation:** 2899 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3885 | 102.955 | 96.309 | +7.86% | -0.09% | 1.71x | 7.4 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05055 | 94.717 | 94.534 | +6.02% | +0.50% | 0.77x | 2.0 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PAXG/USD | 3741.28 | 70.037 | 75.931 | +3.08% | +0.17% | 0.32x | 1.3 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CT/USD | 0.1401 | 66.448 | 50.378 | +4.16% | +1.22% | 2.00x | 21.4 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | TRIA/USD | 0.002564 | 63.021 | 60.231 | +6.57% | +1.90% | 0.33x | 31.2 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | INJ/USD | 6.181 | 62.254 | 68.387 | +2.61% | +0.19% | 0.29x | 9.7 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XAUT/USD | 3740.9 | 60.413 | 64.949 | +3.00% | +0.17% | 0.46x | 0.3 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.8112 | 59.976 | 68.563 | +4.59% | -0.63% | 0.46x | 8.6 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 64.61 | 50.928 | 58.807 | +0.65% | -0.51% | 0.47x | 1.5 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.59506 | 43.602 | 52.727 | +3.31% | -0.30% | 0.24x | 13.3 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.04627 | 35.133 | 42.016 | +1.80% | +0.43% | 0.10x | 8.6 | 2026-12-03T19:14:24.793684+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.309 | 3.3885 | -0.09% | 1.71x |
| 2 | NIGHT/USD | 94.534 | 0.05055 | +0.50% | 0.77x |
| 3 | PAXG/USD | 75.931 | 3741.28 | +0.17% | 0.32x |
| 4 | TRUMP/USD | 68.563 | 0.8112 | -0.63% | 0.46x |
| 5 | INJ/USD | 68.387 | 6.181 | +0.19% | 0.29x |
| 6 | XAUT/USD | 64.949 | 3740.9 | +0.17% | 0.46x |
| 7 | TRIA/USD | 60.231 | 0.002564 | +1.90% | 0.33x |
| 8 | HYPE/USD | 58.807 | 64.61 | -0.51% | 0.47x |
| 9 | MORPHO/USD | 52.727 | 1.59506 | -0.30% | 0.24x |
| 10 | CT/USD | 50.378 | 0.1401 | +1.22% | 2.00x |
| 11 | XPL/USD | 42.016 | 0.04627 | +0.43% | 0.10x |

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

- Persisted scans: 2899; predictions: 26486; observations: 1758452.
- Matured sampled outcomes across 1/6/24/48h: 73197; gap abstentions: 28095. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47181864854 · **Generation:** 2899 · **Legacy run:** 47181864854
**Main quote time:** 2026-12-03T19:14:30.113420+00:00 · **Legacy report time:** 2026-12-03T19:15:14.408891+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3885 | 102.96 | -0.09% | 1.71x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.05055 | 94.72 | +0.50% | 0.77x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | PAXG/USD | 3741.28 | 70.04 | +0.17% | 0.32x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | CT/USD ⭐ | 0.1401 | 66.45 | +1.22% | 2.00x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 5 | TRIA/USD | 0.002564 | 63.02 | +1.90% | 0.33x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |
| 6 | INJ/USD | 6.181 | 62.25 | +0.19% | 0.29x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | XAUT/USD | 3740.9 | 60.41 | +0.17% | 0.46x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRUMP/USD | 0.8112 | 59.98 | -0.63% | 0.46x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD | 64.61 | 50.93 | -0.51% | 0.47x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | MORPHO/USD | 1.59506 | 43.60 | -0.30% | 0.24x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 11 | XPL/USD | 0.04627 | 35.13 | +0.43% | 0.10x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1401 | 79.59 | +0.43% | 2.79x | 3125 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
