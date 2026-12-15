# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T05:58:07.961799+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49474802484
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1ab5fbf600a119f6ddf244d0b0ec2c1c0390b115 (atomic ledger/results publication)
**Ledger generation:** 4213 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.04032 | 77.815 | 59.351 | +4.95% | +1.32% | 2.19x | 14.9 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | STRONG 89/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | FHE/USD | 0.02012 | 70.212 | 63.920 | +10.73% | -1.74% | 4.01x | 24.9 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00768 | 65.461 | 68.254 | +5.64% | -0.77% | 1.11x | 26.1 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | QNT/USD | 115.43 | 60.778 | 68.007 | +3.81% | -0.05% | 0.30x | 6.1 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1008 | 60.702 | 47.684 | +1.31% | -0.40% | 8.27x | 9.9 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09311 | 56.119 | 56.382 | +2.32% | +0.33% | 0.81x | 6.4 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XAUT/USD | 3677.5 | 54.091 | 38.751 | +0.84% | +0.07% | 58.95x | 0.3 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.08425 | 48.467 | 47.678 | +3.60% | -1.57% | 1.86x | 20.3 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.0345 | 41.638 | 47.561 | +0.26% | -0.17% | 0.49x | 2.9 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | FET/USD | 0.0823 | 20.233 | 25.817 | +0.49% | -0.48% | 0.68x | 24.4 | 2026-12-15T05:58:01.293048+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 68.254 | 0.00768 | -0.77% | 1.11x |
| 2 | QNT/USD | 68.007 | 115.43 | -0.05% | 0.30x |
| 3 | FHE/USD | 63.920 | 0.02012 | -1.74% | 4.01x |
| 4 | SAPIEN/USD | 59.351 | 0.04032 | +1.32% | 2.19x |
| 5 | ALGO/USD | 56.382 | 0.09311 | +0.33% | 0.81x |
| 6 | ENA/USD | 47.684 | 0.1008 | -0.40% | 8.27x |
| 7 | TRUST/USD | 47.678 | 0.08425 | -1.57% | 1.86x |
| 8 | NIGHT/USD | 47.561 | 0.0345 | -0.17% | 0.49x |
| 9 | XAUT/USD | 38.751 | 3677.5 | +0.07% | 58.95x |
| 10 | FET/USD | 25.817 | 0.0823 | -0.48% | 0.68x |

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

- Persisted scans: 4213; predictions: 40491; observations: 2548572.
- Matured sampled outcomes across 1/6/24/48h: 120856; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49474802484 · **Generation:** 4213 · **Legacy run:** 49474802484
**Main quote time:** 2026-12-15T05:58:07.961799+00:00 · **Legacy report time:** 2026-12-15T05:58:31.647866+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD ⭐ | 0.04032 | 77.82 | +1.32% | 2.19x | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 2 | FHE/USD | 0.02012 | 70.21 | -1.74% | 4.01x | MODERATE 55/100 | EXTREME 89/100 | Do nothing |
| 3 | MON/USD | 0.00768 | 65.46 | -0.77% | 1.11x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | QNT/USD | 115.43 | 60.78 | -0.05% | 0.30x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | ENA/USD | 0.1008 | 60.70 | -0.40% | 8.27x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.09311 | 56.12 | +0.33% | 0.81x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | XAUT/USD ⭐ | 3677.5 | 54.09 | +0.07% | 58.95x | STRONG 82/100 | HIGH 60/100 | Watch |
| 8 | TRUST/USD | 0.08425 | 48.47 | -1.57% | 1.86x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | NIGHT/USD | 0.0345 | 41.64 | -0.17% | 0.49x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | FET/USD | 0.0823 | 20.23 | -0.48% | 0.68x | WEAK 5/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD ⭐ | 0.04022 | 80.02 | +1.32% | 2.19x | 6113 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3677.5 | 46.87 | +0.07% | 58.95x | 1482 | STRONG 78/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SAPIEN/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
