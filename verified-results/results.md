# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T19:22:40.533144+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50668197487
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aa6c4a2f7857384b9ccd7447352bb1a187ccfade (atomic ledger/results publication)
**Ledger generation:** 4810 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.673 | 93.319 | 95.251 | +10.84% | +0.95% | 0.33x | 9.5 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11411 | 84.265 | 85.020 | +9.22% | +0.69% | 0.58x | 12.3 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 66.94 | 74.893 | 58.244 | +0.68% | +0.33% | 2.97x | 3.0 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PROS/USD | 0.6571 | 71.051 | 73.711 | +9.44% | -0.23% | 0.85x | 7.6 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.9049 | 69.342 | 73.217 | +8.61% | -0.28% | 0.75x | 11.3 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04082 | 65.333 | 73.812 | +4.64% | -0.27% | 0.29x | 2.5 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XMR/USD | 383.27 | 65.010 | 47.458 | +0.77% | +0.51% | 5.15x | 25.9 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 8 | LTC/USD | 44.22 | 60.343 | 56.164 | +0.91% | +0.18% | 1.33x | 2.3 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.519 | 57.738 | 56.034 | +3.86% | +0.34% | 1.00x | 11.2 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | LINK/USD | 7.94673 | 47.865 | 51.490 | +0.57% | +0.01% | 0.63x | 1.0 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1574 | 34.971 | 38.991 | +2.34% | +0.51% | 0.34x | 19.1 | 2026-12-20T19:22:33.978855+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.251 | 31.673 | +0.95% | 0.33x |
| 2 | ALGO/USD | 85.020 | 0.11411 | +0.69% | 0.58x |
| 3 | NIGHT/USD | 73.812 | 0.04082 | -0.27% | 0.29x |
| 4 | PROS/USD | 73.711 | 0.6571 | -0.23% | 0.85x |
| 5 | PIEVERSE/USD | 73.217 | 3.9049 | -0.28% | 0.75x |
| 6 | HYPE/USD | 58.244 | 66.94 | +0.33% | 2.97x |
| 7 | LTC/USD | 56.164 | 44.22 | +0.18% | 1.33x |
| 8 | PEARL/USD | 56.034 | 1.519 | +0.34% | 1.00x |
| 9 | LINK/USD | 51.490 | 7.94673 | +0.01% | 0.63x |
| 10 | XMR/USD | 47.458 | 383.27 | +0.51% | 5.15x |
| 11 | PONS/USD | 38.991 | 0.1574 | +0.51% | 0.34x |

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

- Persisted scans: 4810; predictions: 47313; observations: 2906376.
- Matured sampled outcomes across 1/6/24/48h: 139744; gap abstentions: 46002. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50668197487 · **Generation:** 4810 · **Legacy run:** 50668197487
**Main quote time:** 2026-12-20T19:22:40.533144+00:00 · **Legacy report time:** 2026-12-20T19:23:22.826203+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.673 | 93.32 | +0.95% | 0.33x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.11411 | 84.27 | +0.69% | 0.58x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD ⭐ | 66.94 | 74.89 | +0.33% | 2.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PROS/USD | 0.6571 | 71.05 | -0.23% | 0.85x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 5 | PIEVERSE/USD | 3.9049 | 69.34 | -0.28% | 0.75x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 6 | NIGHT/USD | 0.04082 | 65.33 | -0.27% | 0.29x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | XMR/USD | 383.27 | 65.01 | +0.51% | 5.15x | STRONG 78/100 | HIGH 67/100 | Watch |
| 8 | LTC/USD ⭐ | 44.22 | 60.34 | +0.18% | 1.33x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | PEARL/USD | 1.519 | 57.74 | +0.34% | 1.00x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 10 | LINK/USD | 7.94673 | 47.87 | +0.01% | 0.63x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | PONS/USD | 0.1574 | 34.97 | +0.51% | 0.34x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.94 | 66.02 | +0.33% | 2.97x | 8075 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 44.22 | 57.80 | +0.18% | 1.33x | 11829 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 60.34 | 50.94 | +0.13% | 1.06x | 27356 | MODERATE 50/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
