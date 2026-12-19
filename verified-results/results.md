# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T23:16:47.044491+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50551962636
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5a446aebe227160f286bf53d48055242a8b7c150 (atomic ledger/results publication)
**Ledger generation:** 4726 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.6551 | 93.097 | 97.370 | +8.79% | -0.38% | 0.76x | 5.3 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79285 | 89.907 | 75.663 | +2.96% | -0.15% | 2.63x | 0.1 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03884 | 88.749 | 88.162 | +8.25% | +0.39% | 0.86x | 2.6 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 60.19 | 88.637 | 84.504 | +4.33% | +0.00% | 1.41x | 1.7 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0499992 | 84.276 | 77.634 | +4.41% | -0.12% | 1.72x | 1.0 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47081 | 82.366 | 76.130 | +3.02% | -0.10% | 1.67x | 0.0 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 43.72 | 82.173 | 85.218 | +4.64% | -0.79% | 1.09x | 4.6 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XMR/USD | 378.19 | 81.244 | 92.294 | +5.65% | -0.73% | 0.26x | 4.5 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | PEPE/USD | 4.131e-06 | 81.194 | 82.976 | +4.34% | -0.60% | 1.12x | 2.4 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.611 | 75.370 | 78.360 | +3.45% | -0.10% | 0.75x | 1.6 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1560.72 | 71.710 | 76.283 | +3.04% | -0.06% | 0.57x | 0.1 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | UNI/USD | 4.557 | 68.334 | 74.844 | +4.77% | +0.06% | 0.32x | 0.2 | 2026-12-19T23:16:40.689456+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.370 | 178.6551 | -0.38% | 0.76x |
| 2 | XMR/USD | 92.294 | 378.19 | -0.73% | 0.26x |
| 3 | NIGHT/USD | 88.162 | 0.03884 | +0.39% | 0.86x |
| 4 | LTC/USD | 85.218 | 43.72 | -0.79% | 1.09x |
| 5 | SOL/USD | 84.504 | 60.19 | +0.00% | 1.41x |
| 6 | PEPE/USD | 82.976 | 4.131e-06 | -0.60% | 1.12x |
| 7 | SUI/USD | 78.360 | 0.611 | -0.10% | 0.75x |
| 8 | XDG/USD | 77.634 | 0.0499992 | -0.12% | 1.72x |
| 9 | ETH/USD | 76.283 | 1560.72 | -0.06% | 0.57x |
| 10 | XBT/USD | 76.130 | 47081 | -0.10% | 1.67x |
| 11 | XRP/USD | 75.663 | 0.79285 | -0.15% | 2.63x |
| 12 | UNI/USD | 74.844 | 4.557 | +0.06% | 0.32x |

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

- Persisted scans: 4726; predictions: 46576; observations: 2855763.
- Matured sampled outcomes across 1/6/24/48h: 137206; gap abstentions: 45062. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50551962636 · **Generation:** 4726 · **Legacy run:** 50551962636
**Main quote time:** 2026-12-19T23:16:47.044491+00:00 · **Legacy report time:** 2026-12-19T23:17:17.974795+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.6551 | 93.10 | -0.38% | 0.76x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 2 | XRP/USD | 0.79285 | 89.91 | -0.15% | 2.63x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03884 | 88.75 | +0.39% | 0.86x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 60.19 | 88.64 | +0.00% | 1.41x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD | 0.0499992 | 84.28 | -0.12% | 1.72x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47081 | 82.37 | -0.10% | 1.67x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 43.72 | 82.17 | -0.79% | 1.09x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 8 | XMR/USD | 378.19 | 81.24 | -0.73% | 0.26x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | PEPE/USD | 4.131e-06 | 81.19 | -0.60% | 1.12x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.611 | 75.37 | -0.10% | 0.75x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1560.72 | 71.71 | -0.06% | 0.57x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | UNI/USD | 4.557 | 68.33 | +0.06% | 0.32x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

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
