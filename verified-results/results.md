# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T23:39:22.996727+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48187997595
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6c7166444e61e6e06f3168b4cff45609aba6f4d8 (atomic ledger/results publication)
**Ledger generation:** 3468 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 347.1 | 99.626 | 95.674 | +9.90% | -1.08% | 1.93x | 8.7 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.94 | 94.834 | 80.334 | +3.74% | -0.10% | 2.80x | 1.7 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 774.89 | 84.134 | 86.370 | +4.77% | +0.16% | 0.70x | 4.0 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79142 | 72.071 | 58.984 | +0.59% | -0.09% | 2.35x | 0.3 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0487375 | 71.990 | 57.372 | +0.41% | -0.08% | 4.28x | 0.3 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.71e-06 | 65.073 | 66.975 | +3.34% | +0.00% | 0.81x | 5.4 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 60.01 | 64.000 | 64.945 | +1.54% | -0.07% | 0.94x | 1.7 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5924 | 53.296 | 51.956 | +0.63% | +0.17% | 1.05x | 1.7 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.694 | 52.667 | 52.215 | +2.28% | -0.11% | 1.10x | 5.3 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.9432 | 52.392 | 57.031 | +0.53% | -0.50% | 0.78x | 3.4 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.268912 | 47.356 | 44.342 | +1.14% | -0.09% | 1.34x | 0.5 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 12 | POL/USD | 0.06092 | 41.077 | 31.314 | +0.59% | +0.07% | 1.94x | 9.9 | 2026-12-08T23:39:15.231756+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.674 | 347.1 | -1.08% | 1.93x |
| 2 | ZEC/USD | 86.370 | 774.89 | +0.16% | 0.70x |
| 3 | HYPE/USD | 80.334 | 59.94 | -0.10% | 2.80x |
| 4 | PEPE/USD | 66.975 | 3.71e-06 | +0.00% | 0.81x |
| 5 | SOL/USD | 64.945 | 60.01 | -0.07% | 0.94x |
| 6 | XRP/USD | 58.984 | 0.79142 | -0.09% | 2.35x |
| 7 | XDG/USD | 57.372 | 0.0487375 | -0.08% | 4.28x |
| 8 | NEAR/USD | 57.031 | 2.9432 | -0.50% | 0.78x |
| 9 | AVAX/USD | 52.215 | 5.694 | -0.11% | 1.10x |
| 10 | SUI/USD | 51.956 | 0.5924 | +0.17% | 1.05x |
| 11 | TRX/USD | 44.342 | 0.268912 | -0.09% | 1.34x |
| 12 | POL/USD | 31.314 | 0.06092 | +0.07% | 1.94x |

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

- Persisted scans: 3468; predictions: 32531; observations: 2102661.
- Matured sampled outcomes across 1/6/24/48h: 92078; gap abstentions: 35106. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48187997595 · **Generation:** 3468 · **Legacy run:** 48187997595
**Main quote time:** 2026-12-08T23:39:22.996727+00:00 · **Legacy report time:** 2026-12-08T23:39:50.773885+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 347.1 | 99.63 | -1.08% | 1.93x | STRONG 70/100 | HIGH 65/100 | Watch |
| 2 | HYPE/USD | 59.94 | 94.83 | -0.10% | 2.80x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 774.89 | 84.13 | +0.16% | 0.70x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | XRP/USD | 0.79142 | 72.07 | -0.09% | 2.35x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0487375 | 71.99 | -0.08% | 4.28x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.71e-06 | 65.07 | +0.00% | 0.81x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 60.01 | 64.00 | -0.07% | 0.94x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | SUI/USD | 0.5924 | 53.30 | +0.17% | 1.05x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 9 | AVAX/USD | 5.694 | 52.67 | -0.11% | 1.10x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | NEAR/USD | 2.9432 | 52.39 | -0.50% | 0.78x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | TRX/USD | 0.268912 | 47.36 | -0.09% | 1.34x | WEAK 44/100 | HIGH 66/100 | Watch |
| 12 | POL/USD | 0.06092 | 41.08 | +0.07% | 1.94x | MODERATE 56/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04019 | 67.60 | +0.88% | 1.37x | 8292 | STRONG 74/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
