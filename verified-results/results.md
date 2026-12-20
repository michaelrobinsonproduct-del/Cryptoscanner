# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T22:23:43.003572+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50687161638
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 42ea9370aa52d6c4f34da96083e8e6aface369cf (atomic ledger/results publication)
**Ledger generation:** 4823 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.267 | 101.619 | 95.679 | +9.42% | +0.01% | 1.59x | 8.6 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04112 | 79.428 | 79.639 | +5.41% | +0.29% | 0.83x | 2.4 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10801 | 76.581 | 76.336 | +3.38% | -0.06% | 1.06x | 4.6 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6656 | 75.663 | 76.340 | +10.86% | +0.42% | 0.72x | 3.0 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | APR/USD | 0.02286 | 73.461 | 67.508 | +8.19% | +0.88% | 1.15x | 17.5 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8595 | 73.058 | 72.143 | +7.34% | -0.25% | 1.22x | 14.0 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XMR/USD | 386.76 | 62.465 | 64.231 | +1.69% | -0.16% | 0.90x | 5.2 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 66.92 | 49.021 | 58.780 | +0.65% | -0.16% | 0.11x | 1.5 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PONS/USD | 0.1543 | 24.071 | 30.988 | +0.33% | +0.32% | 0.15x | 6.5 | 2026-12-20T22:23:36.542301+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.679 | 31.267 | +0.01% | 1.59x |
| 2 | NIGHT/USD | 79.639 | 0.04112 | +0.29% | 0.83x |
| 3 | PROS/USD | 76.340 | 0.6656 | +0.42% | 0.72x |
| 4 | ALGO/USD | 76.336 | 0.10801 | -0.06% | 1.06x |
| 5 | PIEVERSE/USD | 72.143 | 3.8595 | -0.25% | 1.22x |
| 6 | APR/USD | 67.508 | 0.02286 | +0.88% | 1.15x |
| 7 | XMR/USD | 64.231 | 386.76 | -0.16% | 0.90x |
| 8 | HYPE/USD | 58.780 | 66.92 | -0.16% | 0.11x |
| 9 | PONS/USD | 30.988 | 0.1543 | +0.32% | 0.15x |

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

- Persisted scans: 4823; predictions: 47461; observations: 2914215.
- Matured sampled outcomes across 1/6/24/48h: 140237; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50687161638 · **Generation:** 4823 · **Legacy run:** 50687161638
**Main quote time:** 2026-12-20T22:23:43.003572+00:00 · **Legacy report time:** 2026-12-20T22:24:16.042697+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.267 | 101.62 | +0.01% | 1.59x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.04112 | 79.43 | +0.29% | 0.83x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.10801 | 76.58 | -0.06% | 1.06x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | PROS/USD | 0.6656 | 75.66 | +0.42% | 0.72x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 5 | APR/USD ⭐ | 0.02286 | 73.46 | +0.88% | 1.15x | STRONG 77/100 | VERY_HIGH 80/100 | Watch |
| 6 | PIEVERSE/USD | 3.8595 | 73.06 | -0.25% | 1.22x | WEAK 42/100 | VERY_HIGH 79/100 | Watch |
| 7 | XMR/USD | 386.76 | 62.46 | -0.16% | 0.90x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 66.92 | 49.02 | -0.16% | 0.11x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PONS/USD | 0.1543 | 24.07 | +0.32% | 0.15x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APR/USD ⭐ | 0.02286 | 60.14 | +0.88% | 1.15x | 975 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** APR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
