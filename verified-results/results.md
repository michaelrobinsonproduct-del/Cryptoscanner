# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T22:09:54.858453+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48657484004
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8a3e9d649649d82188f856ef6c5cec36c7ad3d9b (atomic ledger/results publication)
**Ledger generation:** 3725 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3114 | 88.686 | 73.203 | +9.96% | +2.15% | 1.47x | 16.0 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09965 | 79.342 | 88.093 | +5.93% | -1.03% | 0.64x | 16.1 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | CAP/USD | 0.09964 | 77.434 | 83.095 | +6.98% | -0.45% | 0.66x | 4.4 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | FET/USD | 0.0887 | 64.191 | 49.752 | +2.07% | -0.11% | 3.50x | 11.3 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | LTC/USD | 36.24 | 62.246 | 58.867 | +0.95% | +1.00% | 0.84x | 5.5 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | APE/USD | 0.0507 | 57.315 | 61.382 | +4.24% | -0.04% | 0.61x | 2.0 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4533 | 36.019 | 39.406 | +1.02% | +0.05% | 0.63x | 0.7 | 2026-12-10T22:09:48.866536+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.093 | 0.09965 | -1.03% | 0.64x |
| 2 | CAP/USD | 83.095 | 0.09964 | -0.45% | 0.66x |
| 3 | GRASS/USD | 73.203 | 0.3114 | +2.15% | 1.47x |
| 4 | APE/USD | 61.382 | 0.0507 | -0.04% | 0.61x |
| 5 | LTC/USD | 58.867 | 36.24 | +1.00% | 0.84x |
| 6 | FET/USD | 49.752 | 0.0887 | -0.11% | 3.50x |
| 7 | PEARL/USD | 39.406 | 1.4533 | +0.05% | 0.63x |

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

- Persisted scans: 3725; predictions: 35035; observations: 2255488.
- Matured sampled outcomes across 1/6/24/48h: 99277; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48657484004 · **Generation:** 3725 · **Legacy run:** 48657484004
**Main quote time:** 2026-12-10T22:09:54.858453+00:00 · **Legacy report time:** 2026-12-10T22:10:39.648063+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3114 | 88.69 | +2.15% | 1.47x | STRONG 94/100 | HIGH 66/100 | Watch |
| 2 | ALGO/USD | 0.09965 | 79.34 | -1.03% | 0.64x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 3 | CAP/USD | 0.09964 | 77.43 | -0.45% | 0.66x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | FET/USD | 0.0887 | 64.19 | -0.11% | 3.50x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 5 | LTC/USD | 36.24 | 62.25 | +1.00% | 0.84x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | APE/USD | 0.0507 | 57.32 | -0.04% | 0.61x | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | PEARL/USD | 1.4533 | 36.02 | +0.05% | 0.63x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3126 | 74.91 | +1.63% | 1.23x | 2083 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
