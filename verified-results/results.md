# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T22:27:19.672310+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52180215146
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6270ca9ab9e26ccf4f941504cf05118b179e6221 (atomic ledger/results publication)
**Ledger generation:** 5612 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003385 | 91.539 | 80.078 | +8.18% | -0.53% | 2.41x | 5.9 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 403.26 | 79.166 | 80.332 | +3.64% | +0.42% | 0.67x | 0.2 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03958 | 61.401 | 66.365 | +3.23% | -0.18% | 0.59x | 2.5 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.7155 | 57.009 | 59.294 | +3.83% | -0.36% | 0.95x | 21.1 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | RIVER/USD | 1.3539 | 55.661 | 61.488 | +11.89% | -1.67% | 1.25x | 31.9 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | XBT/USD | 49571.4 | 54.462 | 58.871 | +0.55% | -0.32% | 0.72x | 0.0 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1582.93 | 52.746 | 56.660 | +0.30% | -0.13% | 0.68x | 0.9 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SOL/USD | 60.15 | 51.594 | 56.856 | +0.38% | -0.27% | 0.61x | 1.7 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 69.76 | 44.960 | 55.167 | +0.39% | -0.46% | 0.21x | 2.9 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.5708 | 32.764 | 43.640 | +0.59% | -0.38% | 0.10x | 6.1 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AAVE/USD | 95.18 | 22.551 | 32.852 | +0.28% | -0.24% | 0.09x | 5.3 | 2026-12-27T22:27:12.951725+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 80.332 | 403.26 | +0.42% | 0.67x |
| 2 | PUMP/USD | 80.078 | 0.003385 | -0.53% | 2.41x |
| 3 | NIGHT/USD | 66.365 | 0.03958 | -0.18% | 0.59x |
| 4 | RIVER/USD | 61.488 | 1.3539 | -1.67% | 1.25x |
| 5 | DGAI/USD | 59.294 | 0.7155 | -0.36% | 0.95x |
| 6 | XBT/USD | 58.871 | 49571.4 | -0.32% | 0.72x |
| 7 | SOL/USD | 56.856 | 60.15 | -0.27% | 0.61x |
| 8 | ETH/USD | 56.660 | 1582.93 | -0.13% | 0.68x |
| 9 | HYPE/USD | 55.167 | 69.76 | -0.46% | 0.21x |
| 10 | UNI/USD | 43.640 | 4.5708 | -0.38% | 0.10x |
| 11 | AAVE/USD | 32.852 | 95.18 | -0.24% | 0.09x |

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

- Persisted scans: 5612; predictions: 54210; observations: 3388943.
- Matured sampled outcomes across 1/6/24/48h: 164513; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52180215146 · **Generation:** 5612 · **Legacy run:** 52180215146
**Main quote time:** 2026-12-27T22:27:19.672310+00:00 · **Legacy report time:** 2026-12-27T22:27:50.249461+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003385 | 91.54 | -0.53% | 2.41x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 403.26 | 79.17 | +0.42% | 0.67x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.03958 | 61.40 | -0.18% | 0.59x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 4 | DGAI/USD | 0.7155 | 57.01 | -0.36% | 0.95x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | RIVER/USD | 1.3539 | 55.66 | -1.67% | 1.25x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | XBT/USD | 49571.4 | 54.46 | -0.32% | 0.72x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ETH/USD | 1582.93 | 52.75 | -0.13% | 0.68x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SOL/USD | 60.15 | 51.59 | -0.27% | 0.61x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | HYPE/USD | 69.76 | 44.96 | -0.46% | 0.21x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | UNI/USD | 4.5708 | 32.76 | -0.38% | 0.10x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AAVE/USD | 95.18 | 22.55 | -0.24% | 0.09x | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing |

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
