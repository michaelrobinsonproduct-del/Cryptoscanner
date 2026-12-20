# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T11:47:27.413820+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50620277799
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdcc97a814f005178da819dc9a7f00c0bc13eecf (atomic ledger/results publication)
**Ledger generation:** 4778 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.78 | 89.584 | 76.278 | +4.22% | -0.34% | 9.44x | 9.4 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | BASED/USD | 0.06055 | 74.281 | 59.778 | +5.32% | -0.10% | 2.78x | 16.6 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11053 | 72.820 | 75.000 | +5.79% | -0.23% | 0.89x | 16.3 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6583 | 68.350 | 64.065 | +9.64% | +1.05% | 0.90x | 25.9 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.12169 | 65.304 | 62.046 | +7.35% | -2.35% | 10.73x | 36.3 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4872 | 43.840 | 47.737 | +1.69% | +0.29% | 0.47x | 0.7 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03933 | 40.722 | 43.038 | +0.82% | +0.05% | 0.74x | 2.5 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 3.7109 | 31.842 | 48.317 | +3.21% | -2.49% | 0.60x | 15.9 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | WEAK 16/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | PONS/USD | 0.1557 | 31.444 | 33.225 | +1.24% | +0.26% | 0.69x | 12.8 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | EIGEN/USD | 0.0861 | 20.707 | 34.552 | +1.89% | -0.92% | 0.07x | 23.4 | 2026-12-20T11:47:19.784633+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.278 | 29.78 | -0.34% | 9.44x |
| 2 | ALGO/USD | 75.000 | 0.11053 | -0.23% | 0.89x |
| 3 | PROS/USD | 64.065 | 0.6583 | +1.05% | 0.90x |
| 4 | USELESS/USD | 62.046 | 0.12169 | -2.35% | 10.73x |
| 5 | BASED/USD | 59.778 | 0.06055 | -0.10% | 2.78x |
| 6 | PIEVERSE/USD | 48.317 | 3.7109 | -2.49% | 0.60x |
| 7 | PEARL/USD | 47.737 | 1.4872 | +0.29% | 0.47x |
| 8 | NIGHT/USD | 43.038 | 0.03933 | +0.05% | 0.74x |
| 9 | EIGEN/USD | 34.552 | 0.0861 | -0.92% | 0.07x |
| 10 | PONS/USD | 33.225 | 0.1557 | +0.26% | 0.69x |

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

- Persisted scans: 4778; predictions: 46984; observations: 2887080.
- Matured sampled outcomes across 1/6/24/48h: 138768; gap abstentions: 45683. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50620277799 · **Generation:** 4778 · **Legacy run:** 50620277799
**Main quote time:** 2026-12-20T11:47:27.413820+00:00 · **Legacy report time:** 2026-12-20T11:47:58.542064+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.78 | 89.58 | -0.34% | 9.44x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | BASED/USD | 0.06055 | 74.28 | -0.10% | 2.78x | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 3 | ALGO/USD | 0.11053 | 72.82 | -0.23% | 0.89x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 4 | PROS/USD | 0.6583 | 68.35 | +1.05% | 0.90x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 5 | USELESS/USD | 0.12169 | 65.30 | -2.35% | 10.73x | MODERATE 48/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | PEARL/USD | 1.4872 | 43.84 | +0.29% | 0.47x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 7 | NIGHT/USD | 0.03933 | 40.72 | +0.05% | 0.74x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 3.7109 | 31.84 | -2.49% | 0.60x | WEAK 16/100 | EXTREME 91/100 | Do nothing |
| 9 | PONS/USD | 0.1557 | 31.44 | +0.26% | 0.69x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 10 | EIGEN/USD | 0.0861 | 20.71 | -0.92% | 0.07x | WEAK 5/100 | EXTREME 93/100 | Do nothing |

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
