# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T06:47:22.618437+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50592263868
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b201bd3eda1c5a0b9898896d3c80953acff0d44 (atomic ledger/results publication)
**Ledger generation:** 4757 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0484 | 91.883 | 77.500 | +8.81% | -0.12% | 5.42x | 16.6 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 29.649 | 72.445 | 70.581 | +3.76% | +0.36% | 1.00x | 7.4 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.1053 | 54.818 | 41.853 | +0.78% | -0.41% | 2.59x | 5.7 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.3179 | 53.772 | 57.582 | +10.05% | +0.09% | 0.57x | 40.7 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | WEAK 32/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1593 | 50.554 | 50.086 | +3.58% | -0.06% | 1.08x | 12.6 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | EIGEN/USD | 0.088 | 50.075 | 43.525 | +4.14% | +0.11% | 1.60x | 34.1 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | QNT/USD | 125.01 | 49.923 | 36.996 | +0.40% | -0.41% | 23.26x | 6.4 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PROS/USD | 0.6023 | 31.491 | 24.796 | +0.32% | +0.67% | 1.34x | 18.3 | 2026-12-20T06:47:17.667933+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 77.500 | 0.0484 | -0.12% | 5.42x |
| 2 | VVV/USD | 70.581 | 29.649 | +0.36% | 1.00x |
| 3 | RIVER/USD | 57.582 | 1.3179 | +0.09% | 0.57x |
| 4 | PONS/USD | 50.086 | 0.1593 | -0.06% | 1.08x |
| 5 | EIGEN/USD | 43.525 | 0.088 | +0.11% | 1.60x |
| 6 | ALGO/USD | 41.853 | 0.1053 | -0.41% | 2.59x |
| 7 | QNT/USD | 36.996 | 125.01 | -0.41% | 23.26x |
| 8 | PROS/USD | 24.796 | 0.6023 | +0.67% | 1.34x |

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

- Persisted scans: 4757; predictions: 46783; observations: 2874425.
- Matured sampled outcomes across 1/6/24/48h: 138215; gap abstentions: 45431. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50592263868 · **Generation:** 4757 · **Legacy run:** 50592263868
**Main quote time:** 2026-12-20T06:47:22.618437+00:00 · **Legacy report time:** 2026-12-20T06:48:03.423752+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0484 | 91.88 | -0.12% | 5.42x | STRONG 71/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD ⭐ | 29.649 | 72.44 | +0.36% | 1.00x | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.1053 | 54.82 | -0.41% | 2.59x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | RIVER/USD | 1.3179 | 53.77 | +0.09% | 0.57x | WEAK 32/100 | EXTREME 97/100 | Do nothing |
| 5 | PONS/USD | 0.1593 | 50.55 | -0.06% | 1.08x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 6 | EIGEN/USD ⭐ | 0.088 | 50.08 | +0.11% | 1.60x | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 7 | QNT/USD | 125.01 | 49.92 | -0.41% | 23.26x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | PROS/USD | 0.6023 | 31.49 | +0.67% | 1.34x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.649 | 79.00 | +0.36% | 1.00x | 7822 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | EIGEN/USD ⭐ | 0.088 | 67.76 | +0.11% | 1.60x | 1930 | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** VVV/USD, EIGEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
