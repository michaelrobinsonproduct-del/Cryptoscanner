# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T05:45:40.097710+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48722318003
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05ed14ee6e556102bffbe66f86859b433dcf03ee (atomic ledger/results publication)
**Ledger generation:** 3764 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10003 | 88.822 | 76.654 | +3.59% | -0.57% | 2.83x | 7.0 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | RIVER/USD | 0.6849 | 74.225 | 61.370 | +6.04% | +1.62% | 1.47x | 23.3 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XLM/USD | 0.12212 | 69.850 | 77.477 | +4.12% | +0.15% | 0.16x | 6.6 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5724 | 65.936 | 50.761 | +0.39% | +0.03% | 4.33x | 3.5 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CAP/USD | 0.103036 | 60.920 | 50.018 | +2.72% | +0.03% | 2.07x | 16.2 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 36.56 | 56.418 | 62.562 | +1.47% | +0.00% | 0.39x | 5.5 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FET/USD | 0.0878 | 53.316 | 47.156 | +1.74% | +0.00% | 1.62x | 11.4 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0471279 | 45.818 | 45.136 | +0.50% | -0.17% | 1.15x | 0.5 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.04147 | 43.620 | 51.539 | +0.58% | +0.07% | 0.17x | 2.4 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.12487 | 39.680 | 41.051 | +0.47% | -0.02% | 0.87x | 5.0 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | STRK/USD | 0.04273 | 34.869 | 43.725 | +1.40% | -0.79% | 0.51x | 16.4 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | XMR/USD | 347.04 | 34.791 | 42.907 | +1.04% | -0.28% | 0.33x | 31.7 | 2026-12-11T05:45:31.788432+00:00 | Not calibrated | WEAK 12/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 77.477 | 0.12212 | +0.15% | 0.16x |
| 2 | ALGO/USD | 76.654 | 0.10003 | -0.57% | 2.83x |
| 3 | LTC/USD | 62.562 | 36.56 | +0.00% | 0.39x |
| 4 | RIVER/USD | 61.370 | 0.6849 | +1.62% | 1.47x |
| 5 | NIGHT/USD | 51.539 | 0.04147 | +0.07% | 0.17x |
| 6 | SUI/USD | 50.761 | 0.5724 | +0.03% | 4.33x |
| 7 | CAP/USD | 50.018 | 0.103036 | +0.03% | 2.07x |
| 8 | FET/USD | 47.156 | 0.0878 | +0.00% | 1.62x |
| 9 | XDG/USD | 45.136 | 0.0471279 | -0.17% | 1.15x |
| 10 | STRK/USD | 43.725 | 0.04273 | -0.79% | 0.51x |
| 11 | XMR/USD | 42.907 | 347.04 | -0.28% | 0.33x |
| 12 | ADA/USD | 41.051 | 0.12487 | -0.02% | 0.87x |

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

- Persisted scans: 3764; predictions: 35422; observations: 2278680.
- Matured sampled outcomes across 1/6/24/48h: 100756; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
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

**Writer:** 48722318003 · **Generation:** 3764 · **Legacy run:** 48722318003
**Main quote time:** 2026-12-11T05:45:40.097710+00:00 · **Legacy report time:** 2026-12-11T05:46:32.470922+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10003 | 88.82 | -0.57% | 2.83x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD ⭐ | 0.6849 | 74.23 | +1.62% | 1.47x | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 3 | XLM/USD | 0.12212 | 69.85 | +0.15% | 0.16x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | SUI/USD | 0.5724 | 65.94 | +0.03% | 4.33x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | CAP/USD | 0.103036 | 60.92 | +0.03% | 2.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 36.56 | 56.42 | +0.00% | 0.39x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | FET/USD | 0.0878 | 53.32 | +0.00% | 1.62x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0471279 | 45.82 | -0.17% | 1.15x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | NIGHT/USD | 0.04147 | 43.62 | +0.07% | 0.17x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.12487 | 39.68 | -0.02% | 0.87x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 11 | STRK/USD | 0.04273 | 34.87 | -0.79% | 0.51x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | XMR/USD | 347.04 | 34.79 | -0.28% | 0.33x | WEAK 12/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00054971 | 70.88 | +0.38% | 4.05x | 4149 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 2 | RIVER/USD ⭐ | 0.6888 | 68.38 | +1.62% | 1.47x | 1579 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |
| 3 | DGAI/USD | 0.76953 | 50.47 | +0.23% | 1.04x | 39626 | MODERATE 45/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
