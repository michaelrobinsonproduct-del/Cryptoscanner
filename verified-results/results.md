# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T07:26:34.474565+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50594974708
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 20239f31aff8b781c2f7cac87dd4872c52b33081 (atomic ledger/results publication)
**Ledger generation:** 4760 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04828 | 83.174 | 76.026 | +8.54% | +1.19% | 1.12x | 20.7 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.2787 | 80.127 | 65.255 | +6.77% | +1.09% | 1.94x | 25.0 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | EIGEN/USD | 0.0882 | 71.755 | 45.734 | +4.38% | +2.20% | 8.61x | 34.1 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | VVV/USD | 29.443 | 68.171 | 65.299 | +3.04% | -0.09% | 1.33x | 7.5 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6065 | 53.773 | 38.028 | +1.02% | +0.15% | 4.07x | 1.6 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1585 | 52.735 | 46.413 | +3.06% | +0.70% | 1.28x | 12.6 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.11615 | 49.719 | 40.581 | +2.46% | +0.54% | 1.65x | 23.2 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | ARB/USD | 0.1137 | 44.182 | 47.184 | +3.08% | -0.35% | 0.88x | 17.6 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.10558 | 40.067 | 41.760 | +1.05% | +0.46% | 0.60x | 10.4 | 2026-12-20T07:26:28.516894+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.026 | 0.04828 | +1.19% | 1.12x |
| 2 | VVV/USD | 65.299 | 29.443 | -0.09% | 1.33x |
| 3 | RIVER/USD | 65.255 | 1.2787 | +1.09% | 1.94x |
| 4 | ARB/USD | 47.184 | 0.1137 | -0.35% | 0.88x |
| 5 | PONS/USD | 46.413 | 0.1585 | +0.70% | 1.28x |
| 6 | EIGEN/USD | 45.734 | 0.0882 | +2.20% | 8.61x |
| 7 | ALGO/USD | 41.760 | 0.10558 | +0.46% | 0.60x |
| 8 | USELESS/USD | 40.581 | 0.11615 | +0.54% | 1.65x |
| 9 | PROS/USD | 38.028 | 0.6065 | +0.15% | 4.07x |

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

- Persisted scans: 4760; predictions: 46807; observations: 2876230.
- Matured sampled outcomes across 1/6/24/48h: 138283; gap abstentions: 45467. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50594974708 · **Generation:** 4760 · **Legacy run:** 50594974708
**Main quote time:** 2026-12-20T07:26:34.474565+00:00 · **Legacy report time:** 2026-12-20T07:27:03.327632+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04828 | 83.17 | +1.19% | 1.12x | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.2787 | 80.13 | +1.09% | 1.94x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 3 | EIGEN/USD ⭐ | 0.0882 | 71.76 | +2.20% | 8.61x | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 4 | VVV/USD | 29.443 | 68.17 | -0.09% | 1.33x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | PROS/USD ⭐ | 0.6065 | 53.77 | +0.15% | 4.07x | STRONG 82/100 | HIGH 60/100 | Watch |
| 6 | PONS/USD ⭐ | 0.1585 | 52.74 | +0.70% | 1.28x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 7 | USELESS/USD ⭐ | 0.11615 | 49.72 | +0.54% | 1.65x | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 8 | ARB/USD | 0.1137 | 44.18 | -0.35% | 0.88x | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | ALGO/USD | 0.10558 | 40.07 | +0.46% | 0.60x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | EIGEN/USD ⭐ | 0.0879 | 83.99 | +2.20% | 8.61x | 2411 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04828 | 80.87 | +1.19% | 1.12x | 4792 | STRONG 80/100 | HIGH 68/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.2787 | 78.70 | +1.09% | 1.94x | 3109 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1585 | 65.07 | +0.70% | 1.28x | 4475 | STRONG 78/100 | HIGH 67/100 | Watch |
| 5 | USELESS/USD ⭐ | 0.11664 | 63.90 | +0.54% | 1.65x | 4252 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 6 | PROS/USD ⭐ | 0.6065 | 55.39 | +0.15% | 4.07x | 4023 | STRONG 83/100 | HIGH 60/100 | Watch |

**Same-run overlap:** STRK/USD, RIVER/USD, EIGEN/USD, PROS/USD, PONS/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
