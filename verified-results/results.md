# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T16:46:21.073503+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49848877413
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c627ba43f10d4b3b36c083ac37d19ca705ed885f (atomic ledger/results publication)
**Ledger generation:** 4401 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.842 | 81.770 | 68.561 | +3.58% | +1.71% | 1.47x | 9.7 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7939 | 66.317 | 59.251 | +4.74% | +0.14% | 1.64x | 18.9 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 3 | TAO/USD | 147.2493 | 65.459 | 66.413 | +1.97% | +0.74% | 0.53x | 4.7 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.557e-06 | 64.877 | 61.066 | +2.89% | -0.08% | 1.42x | 8.5 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.05967 | 62.093 | 52.394 | +2.60% | +0.27% | 1.84x | 8.4 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZBCN/USD | 0.001493 | 53.133 | 61.947 | +7.10% | +0.07% | 0.09x | 33.6 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | WEAK 37/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.02393 | 52.295 | 63.617 | +5.53% | -0.96% | 0.35x | 12.1 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | WEAK 26/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | FIL/USD | 0.378 | 50.378 | 34.715 | +0.77% | +0.13% | 3.34x | 5.3 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XMR/USD | 351.82 | 46.975 | 49.640 | +0.72% | +1.08% | 0.19x | 20.8 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | INJ/USD | 4.699 | 29.352 | 33.639 | +0.49% | +0.30% | 0.42x | 10.6 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | POL/USD | 0.05698 | 25.757 | 33.362 | +0.56% | -0.30% | 0.39x | 7.0 | 2026-12-16T16:46:13.259266+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 68.561 | 23.842 | +1.71% | 1.47x |
| 2 | TAO/USD | 66.413 | 147.2493 | +0.74% | 0.53x |
| 3 | SENT/USD | 63.617 | 0.02393 | -0.96% | 0.35x |
| 4 | ZBCN/USD | 61.947 | 0.001493 | +0.07% | 0.09x |
| 5 | PEPE/USD | 61.066 | 3.557e-06 | -0.08% | 1.42x |
| 6 | TRUMP/USD | 59.251 | 0.7939 | +0.14% | 1.64x |
| 7 | FARTCOIN/USD | 52.394 | 0.05967 | +0.27% | 1.84x |
| 8 | XMR/USD | 49.640 | 351.82 | +1.08% | 0.19x |
| 9 | FIL/USD | 34.715 | 0.378 | +0.13% | 3.34x |
| 10 | INJ/USD | 33.639 | 4.699 | +0.30% | 0.42x |
| 11 | POL/USD | 33.362 | 0.05698 | -0.30% | 0.39x |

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

- Persisted scans: 4401; predictions: 42700; observations: 2660654.
- Matured sampled outcomes across 1/6/24/48h: 125620; gap abstentions: 40075. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49848877413 · **Generation:** 4401 · **Legacy run:** 49848877413
**Main quote time:** 2026-12-16T16:46:21.073503+00:00 · **Legacy report time:** 2026-12-16T16:46:48.783268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.842 | 81.77 | +1.71% | 1.47x | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7939 | 66.32 | +0.14% | 1.64x | STRONG 73/100 | HIGH 66/100 | Watch |
| 3 | TAO/USD | 147.2493 | 65.46 | +0.74% | 0.53x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEPE/USD | 3.557e-06 | 64.88 | -0.08% | 1.42x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | FARTCOIN/USD ⭐ | 0.05967 | 62.09 | +0.27% | 1.84x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 6 | ZBCN/USD | 0.001493 | 53.13 | +0.07% | 0.09x | WEAK 37/100 | EXTREME 87/100 | Do nothing |
| 7 | SENT/USD | 0.02393 | 52.30 | -0.96% | 0.35x | WEAK 26/100 | EXTREME 94/100 | Do nothing |
| 8 | FIL/USD | 0.378 | 50.38 | +0.13% | 3.34x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | XMR/USD | 351.82 | 46.98 | +1.08% | 0.19x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 10 | INJ/USD | 4.699 | 29.35 | +0.30% | 0.42x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 11 | POL/USD | 0.05698 | 25.76 | -0.30% | 0.39x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.91 | 86.53 | +1.71% | 1.47x | 11125 | STRONG 93/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7939 | 76.30 | +0.14% | 1.64x | 5410 | STRONG 78/100 | HIGH 66/100 | Watch |
| 3 | FARTCOIN/USD ⭐ | 0.05985 | 66.06 | +0.27% | 1.84x | 3249 | STRONG 83/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD, TRUMP/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
