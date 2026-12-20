# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T18:01:05.916954+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50658780049
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c7935360ac10d879beafa619bcdddcdd8de97d6f (atomic ledger/results publication)
**Ledger generation:** 4804 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.412 | 93.309 | 89.636 | +6.43% | +0.06% | 1.34x | 20.7 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11298 | 87.541 | 83.446 | +8.14% | -0.41% | 1.62x | 13.3 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6577 | 76.632 | 72.900 | +9.54% | +0.26% | 1.24x | 9.1 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04115 | 76.237 | 79.740 | +5.49% | +0.47% | 0.42x | 2.4 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.9853 | 71.372 | 67.213 | +10.84% | +2.26% | 0.29x | 23.6 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.93602 | 62.434 | 49.034 | +0.43% | -0.32% | 4.26x | 4.3 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 44.06 | 62.026 | 56.565 | +0.55% | -0.29% | 1.69x | 4.5 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1581 | 49.040 | 45.366 | +2.80% | +0.83% | 0.95x | 12.7 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.75138 | 41.582 | 43.262 | +2.08% | +0.05% | 0.81x | 6.4 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4993 | 41.095 | 40.970 | +2.52% | +0.33% | 0.85x | 22.7 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | ARB/USD | 0.1122 | 31.793 | 40.740 | +1.72% | -0.18% | 0.19x | 17.9 | 2026-12-20T18:00:58.949793+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.636 | 30.412 | +0.06% | 1.34x |
| 2 | ALGO/USD | 83.446 | 0.11298 | -0.41% | 1.62x |
| 3 | NIGHT/USD | 79.740 | 0.04115 | +0.47% | 0.42x |
| 4 | PROS/USD | 72.900 | 0.6577 | +0.26% | 1.24x |
| 5 | PIEVERSE/USD | 67.213 | 3.9853 | +2.26% | 0.29x |
| 6 | LTC/USD | 56.565 | 44.06 | -0.29% | 1.69x |
| 7 | LINK/USD | 49.034 | 7.93602 | -0.32% | 4.26x |
| 8 | PONS/USD | 45.366 | 0.1581 | +0.83% | 0.95x |
| 9 | MORPHO/USD | 43.262 | 1.75138 | +0.05% | 0.81x |
| 10 | PEARL/USD | 40.970 | 1.4993 | +0.33% | 0.85x |
| 11 | ARB/USD | 40.740 | 0.1122 | -0.18% | 0.19x |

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

- Persisted scans: 4804; predictions: 47254; observations: 2902758.
- Matured sampled outcomes across 1/6/24/48h: 139548; gap abstentions: 45930. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50658780049 · **Generation:** 4804 · **Legacy run:** 50658780049
**Main quote time:** 2026-12-20T18:01:05.916954+00:00 · **Legacy report time:** 2026-12-20T18:01:34.661913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.412 | 93.31 | +0.06% | 1.34x | STRONG 82/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.11298 | 87.54 | -0.41% | 1.62x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6577 | 76.63 | +0.26% | 1.24x | STRONG 83/100 | HIGH 67/100 | Watch |
| 4 | NIGHT/USD | 0.04115 | 76.24 | +0.47% | 0.42x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | PIEVERSE/USD | 3.9853 | 71.37 | +2.26% | 0.29x | MODERATE 56/100 | EXTREME 87/100 | Do nothing |
| 6 | LINK/USD | 7.93602 | 62.43 | -0.32% | 4.26x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 44.06 | 62.03 | -0.29% | 1.69x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | PONS/USD | 0.1581 | 49.04 | +0.83% | 0.95x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 9 | MORPHO/USD | 1.75138 | 41.58 | +0.05% | 0.81x | WEAK 41/100 | HIGH 67/100 | Watch |
| 10 | PEARL/USD | 1.4993 | 41.10 | +0.33% | 0.85x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 11 | ARB/USD | 0.1122 | 31.79 | -0.18% | 0.19x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.12881 | 88.96 | +2.01% | 8.85x | 6404 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 30.36 | 86.53 | +0.06% | 1.34x | 13444 | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6577 | 82.15 | +0.26% | 1.24x | 5710 | STRONG 86/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
