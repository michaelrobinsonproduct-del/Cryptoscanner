# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T12:47:29.019857+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50626305628
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5dd86474cc6b30feb9dbf9a66fc5fe1f69635adb (atomic ledger/results publication)
**Ledger generation:** 4782 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.331 | 98.725 | 91.782 | +6.15% | +0.81% | 1.29x | 9.6 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10829 | 60.680 | 64.771 | +3.65% | -0.14% | 0.66x | 6.5 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | AERO/USD | 0.4234 | 57.520 | 40.749 | +2.02% | +0.35% | 3.52x | 11.8 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 4 | BASED/USD | 0.06025 | 56.100 | 52.931 | +4.80% | -2.37% | 3.06x | 23.2 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1583 | 55.808 | 41.985 | +2.93% | +2.20% | 1.28x | 19.0 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.0396 | 52.652 | 47.625 | +1.51% | -0.05% | 1.53x | 2.5 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.792 | 50.077 | 54.456 | +5.47% | +0.96% | 0.08x | 35.2 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | WEAK 40/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.94795 | 43.351 | 42.828 | +0.58% | +0.15% | 0.97x | 3.9 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AUD/USD | 0.64807 | 42.891 | 27.860 | +0.31% | +0.01% | 37.64x | 19.4 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4818 | 40.747 | 41.058 | +1.32% | +0.79% | 0.58x | 8.8 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | EIGEN/USD | 0.0881 | 38.480 | 45.958 | +4.26% | -1.57% | 1.04x | 34.0 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | WEAK 19/100 | EXTREME 89/100 | Do nothing | WATCH |
| 12 | ARX/USD | 0.20594 | 26.303 | 29.656 | +1.63% | -0.30% | 0.81x | 25.8 | 2026-12-20T12:47:23.648720+00:00 | Not calibrated | WEAK 8/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.782 | 30.331 | +0.81% | 1.29x |
| 2 | ALGO/USD | 64.771 | 0.10829 | -0.14% | 0.66x |
| 3 | PIEVERSE/USD | 54.456 | 3.792 | +0.96% | 0.08x |
| 4 | BASED/USD | 52.931 | 0.06025 | -2.37% | 3.06x |
| 5 | NIGHT/USD | 47.625 | 0.0396 | -0.05% | 1.53x |
| 6 | EIGEN/USD | 45.958 | 0.0881 | -1.57% | 1.04x |
| 7 | LINK/USD | 42.828 | 7.94795 | +0.15% | 0.97x |
| 8 | PONS/USD | 41.985 | 0.1583 | +2.20% | 1.28x |
| 9 | PEARL/USD | 41.058 | 1.4818 | +0.79% | 0.58x |
| 10 | AERO/USD | 40.749 | 0.4234 | +0.35% | 3.52x |
| 11 | ARX/USD | 29.656 | 0.20594 | -0.30% | 0.81x |
| 12 | AUD/USD | 27.860 | 0.64807 | +0.01% | 37.64x |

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

- Persisted scans: 4782; predictions: 47030; observations: 2889492.
- Matured sampled outcomes across 1/6/24/48h: 138867; gap abstentions: 45707. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50626305628 · **Generation:** 4782 · **Legacy run:** 50626305628
**Main quote time:** 2026-12-20T12:47:29.019857+00:00 · **Legacy report time:** 2026-12-20T12:48:10.799672+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.331 | 98.73 | +0.81% | 1.29x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.10829 | 60.68 | -0.14% | 0.66x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 3 | AERO/USD ⭐ | 0.4234 | 57.52 | +0.35% | 3.52x | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | BASED/USD | 0.06025 | 56.10 | -2.37% | 3.06x | MODERATE 48/100 | EXTREME 89/100 | Do nothing |
| 5 | PONS/USD ⭐ | 0.1583 | 55.81 | +2.20% | 1.28x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 6 | NIGHT/USD | 0.0396 | 52.65 | -0.05% | 1.53x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | PIEVERSE/USD | 3.792 | 50.08 | +0.96% | 0.08x | WEAK 40/100 | EXTREME 87/100 | Do nothing |
| 8 | LINK/USD | 7.94795 | 43.35 | +0.15% | 0.97x | WEAK 42/100 | HIGH 62/100 | Watch |
| 9 | AUD/USD | 0.64807 | 42.89 | +0.01% | 37.64x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 10 | PEARL/USD | 1.4818 | 40.75 | +0.79% | 0.58x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 11 | EIGEN/USD | 0.0881 | 38.48 | -1.57% | 1.04x | WEAK 19/100 | EXTREME 89/100 | Do nothing |
| 12 | ARX/USD | 0.20594 | 26.30 | -0.30% | 0.81x | WEAK 8/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.13026 | 89.56 | +3.79% | 3.30x | 4901 | STRONG 90/100 | VERY_HIGH 82/100 | Watch |
| 2 | VVV/USD ⭐ | 30.322 | 87.73 | +0.81% | 1.29x | 8502 | STRONG 84/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD | 0.05021 | 84.11 | +0.12% | 2.55x | 5696 | STRONG 82/100 | HIGH 61/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1586 | 67.77 | +2.20% | 1.28x | 3535 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 5 | AERO/USD ⭐ | 0.4234 | 52.65 | +0.35% | 3.52x | 2136 | STRONG 91/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** VVV/USD, AERO/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
