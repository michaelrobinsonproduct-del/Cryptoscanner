# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T06:48:20.902500+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49481817836
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 08452c8b9344dc8fb6aef28df3f9c4c8b9f167a5 (atomic ledger/results publication)
**Ledger generation:** 4218 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00779 | 86.782 | 73.673 | +7.15% | +0.90% | 1.86x | 25.7 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SAPIEN/USD | 0.0408 | 84.792 | 69.456 | +6.19% | +2.70% | 1.18x | 12.2 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09211 | 62.674 | 49.997 | +1.22% | -0.46% | 4.43x | 6.5 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MANTRA/USD | 0.001537 | 46.366 | 27.619 | +2.19% | +4.79% | 0.48x | 39.2 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | WEAK 38/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | QNT/USD | 113.63 | 45.606 | 56.354 | +2.19% | -0.84% | 0.34x | 5.3 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | INJ/USD | 4.715 | 44.695 | 51.696 | +1.99% | -0.06% | 0.33x | 6.4 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3677.4 | 29.384 | 38.722 | +0.83% | +0.00% | 0.07x | 0.3 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.08238 | 21.836 | 33.142 | +1.30% | -0.46% | 0.10x | 17.1 | 2026-12-15T06:48:16.767539+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.673 | 0.00779 | +0.90% | 1.86x |
| 2 | SAPIEN/USD | 69.456 | 0.0408 | +2.70% | 1.18x |
| 3 | QNT/USD | 56.354 | 113.63 | -0.84% | 0.34x |
| 4 | INJ/USD | 51.696 | 4.715 | -0.06% | 0.33x |
| 5 | ALGO/USD | 49.997 | 0.09211 | -0.46% | 4.43x |
| 6 | XAUT/USD | 38.722 | 3677.4 | +0.00% | 0.07x |
| 7 | TRUST/USD | 33.142 | 0.08238 | -0.46% | 0.10x |
| 8 | MANTRA/USD | 27.619 | 0.001537 | +4.79% | 0.48x |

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

- Persisted scans: 4218; predictions: 40541; observations: 2551582.
- Matured sampled outcomes across 1/6/24/48h: 121042; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49481817836 · **Generation:** 4218 · **Legacy run:** 49481817836
**Main quote time:** 2026-12-15T06:48:20.902500+00:00 · **Legacy report time:** 2026-12-15T06:48:52.588111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00779 | 86.78 | +0.90% | 1.86x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.0408 | 84.79 | +2.70% | 1.18x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.09211 | 62.67 | -0.46% | 4.43x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | MANTRA/USD | 0.001537 | 46.37 | +4.79% | 0.48x | WEAK 38/100 | EXTREME 97/100 | Do nothing |
| 5 | QNT/USD | 113.63 | 45.61 | -0.84% | 0.34x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | INJ/USD | 4.715 | 44.69 | -0.06% | 0.33x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XAUT/USD | 3677.4 | 29.38 | +0.00% | 0.07x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 8 | TRUST/USD | 0.08238 | 21.84 | -0.46% | 0.10x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00778 | 83.04 | +0.90% | 1.86x | 7366 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.04144 | 80.08 | +2.70% | 1.18x | 6037 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 3 | ENA/USD | 0.0997 | 41.72 | +0.40% | 5.35x | 3613 | MODERATE 66/100 | HIGH 67/100 | Watch |
| 4 | SENT/USD | 0.022554 | 31.81 | +0.43% | 2.15x | 3873 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD, SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
