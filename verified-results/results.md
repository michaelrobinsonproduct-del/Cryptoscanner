# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T23:25:36.418585+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49672570033
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ed3bfd974e71ec6c1e5bf6e876fda9f4e4b8002 (atomic ledger/results publication)
**Ledger generation:** 4308 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.904 | 99.314 | 91.203 | +6.43% | -1.38% | 5.86x | 5.2 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | ALGO/USD | 0.10009 | 89.122 | 94.494 | +9.99% | -1.50% | 1.21x | 11.0 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | DRV/USD | 0.3081 | 86.794 | 71.956 | +8.06% | -0.03% | 3.76x | 10.1 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.14 | 76.277 | 67.409 | +2.00% | -0.81% | 2.29x | 3.2 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.6027 | 71.223 | 71.157 | +10.20% | -0.37% | 1.19x | 19.4 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | FARTCOIN/USD | 0.05803 | 68.386 | 77.876 | +6.46% | -1.31% | 0.70x | 12.1 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | CRV/USD | 0.1225 | 67.618 | 65.300 | +5.07% | -0.30% | 1.38x | 12.3 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03472 | 60.602 | 49.181 | +0.90% | -0.72% | 3.64x | 2.9 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | INJ/USD | 4.7 | 59.525 | 46.854 | +1.67% | -0.47% | 3.19x | 2.1 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TRX/USD | 0.279333 | 57.913 | 43.533 | +0.39% | -0.12% | 2.62x | 1.5 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | STRK/USD | 0.04423 | 57.829 | 67.190 | +4.49% | -0.25% | 0.19x | 13.6 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.3379 | 55.847 | 65.329 | +1.84% | -0.46% | 0.28x | 5.1 | 2026-12-15T23:25:28.569669+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.494 | 0.10009 | -1.50% | 1.21x |
| 2 | VVV/USD | 91.203 | 22.904 | -1.38% | 5.86x |
| 3 | FARTCOIN/USD | 77.876 | 0.05803 | -1.31% | 0.70x |
| 4 | DRV/USD | 71.956 | 0.3081 | -0.03% | 3.76x |
| 5 | PEARL/USD | 71.157 | 1.6027 | -0.37% | 1.19x |
| 6 | HYPE/USD | 67.409 | 62.14 | -0.81% | 2.29x |
| 7 | STRK/USD | 67.190 | 0.04423 | -0.25% | 0.19x |
| 8 | NEAR/USD | 65.329 | 2.3379 | -0.46% | 0.28x |
| 9 | CRV/USD | 65.300 | 0.1225 | -0.30% | 1.38x |
| 10 | NIGHT/USD | 49.181 | 0.03472 | -0.72% | 3.64x |
| 11 | INJ/USD | 46.854 | 4.7 | -0.47% | 3.19x |
| 12 | TRX/USD | 43.533 | 0.279333 | -0.12% | 2.62x |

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

- Persisted scans: 4308; predictions: 41608; observations: 2604995.
- Matured sampled outcomes across 1/6/24/48h: 122873; gap abstentions: 38596. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49672570033 · **Generation:** 4308 · **Legacy run:** 49672570033
**Main quote time:** 2026-12-15T23:25:36.418585+00:00 · **Legacy report time:** 2026-12-15T23:26:11.225541+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.904 | 99.31 | -1.38% | 5.86x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | ALGO/USD | 0.10009 | 89.12 | -1.50% | 1.21x | MODERATE 50/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | DRV/USD | 0.3081 | 86.79 | -0.03% | 3.76x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD | 62.14 | 76.28 | -0.81% | 2.29x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | PEARL/USD | 1.6027 | 71.22 | -0.37% | 1.19x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 6 | FARTCOIN/USD | 0.05803 | 68.39 | -1.31% | 0.70x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 7 | CRV/USD | 0.1225 | 67.62 | -0.30% | 1.38x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 8 | NIGHT/USD | 0.03472 | 60.60 | -0.72% | 3.64x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | INJ/USD | 4.7 | 59.52 | -0.47% | 3.19x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 10 | TRX/USD | 0.279333 | 57.91 | -0.12% | 2.62x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | STRK/USD | 0.04423 | 57.83 | -0.25% | 0.19x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | NEAR/USD | 2.3379 | 55.85 | -0.46% | 0.28x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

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
