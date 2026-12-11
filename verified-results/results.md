# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T16:10:52.853408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48820798095
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 499d5a3170ff8dfbacd35d8fd47d470307ff7a8a (atomic ledger/results publication)
**Ledger generation:** 3809 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.06 | 93.069 | 91.813 | +5.63% | -0.47% | 1.36x | 5.3 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3379 | 82.583 | 77.076 | +11.19% | +1.26% | 0.92x | 17.8 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10234 | 76.667 | 88.608 | +5.99% | -1.80% | 0.71x | 16.6 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | TRUST/USD | 0.07859 | 73.737 | 60.983 | +5.02% | +1.97% | 1.29x | 24.2 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025244 | 67.430 | 71.784 | +8.76% | -0.66% | 0.90x | 8.3 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | TON/USD | 0.779 | 64.210 | 59.875 | +4.85% | +0.13% | 1.37x | 12.9 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1177 | 63.486 | 63.850 | +11.46% | +0.43% | 0.75x | 25.5 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.12061 | 60.304 | 65.789 | +2.83% | -0.27% | 0.59x | 4.1 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5753 | 56.613 | 59.521 | +0.89% | +0.07% | 0.67x | 3.5 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.631 | 53.162 | 39.752 | +0.86% | -0.32% | 14.94x | 5.3 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 11 | AZTEC/USD | 0.00895 | 48.502 | 38.100 | +1.35% | +0.64% | 1.72x | 4.5 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 12 | AUD/USD | 0.65222 | 48.010 | 41.828 | +0.49% | +0.05% | 1.60x | 1.2 | 2026-12-11T16:10:44.142869+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 91.813 | 38.06 | -0.47% | 1.36x |
| 2 | ALGO/USD | 88.608 | 0.10234 | -1.80% | 0.71x |
| 3 | GRASS/USD | 77.076 | 0.3379 | +1.26% | 0.92x |
| 4 | SENT/USD | 71.784 | 0.025244 | -0.66% | 0.90x |
| 5 | XLM/USD | 65.789 | 0.12061 | -0.27% | 0.59x |
| 6 | PONS/USD | 63.850 | 0.1177 | +0.43% | 0.75x |
| 7 | TRUST/USD | 60.983 | 0.07859 | +1.97% | 1.29x |
| 8 | TON/USD | 59.875 | 0.779 | +0.13% | 1.37x |
| 9 | SUI/USD | 59.521 | 0.5753 | +0.07% | 0.67x |
| 10 | AUD/USD | 41.828 | 0.65222 | +0.05% | 1.60x |
| 11 | AVAX/USD | 39.752 | 5.631 | -0.32% | 14.94x |
| 12 | AZTEC/USD | 38.100 | 0.00895 | +0.64% | 1.72x |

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

- Persisted scans: 3809; predictions: 35959; observations: 2305537.
- Matured sampled outcomes across 1/6/24/48h: 103003; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 704 (sampled only; not a success-rate estimate).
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

**Writer:** 48820798095 · **Generation:** 3809 · **Legacy run:** 48820798095
**Main quote time:** 2026-12-11T16:10:52.853408+00:00 · **Legacy report time:** 2026-12-11T16:11:43.710665+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.06 | 93.07 | -0.47% | 1.36x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | GRASS/USD | 0.3379 | 82.58 | +1.26% | 0.92x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.10234 | 76.67 | -1.80% | 0.71x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 4 | TRUST/USD ⭐ | 0.07859 | 73.74 | +1.97% | 1.29x | STRONG 72/100 | HIGH 67/100 | Watch |
| 5 | SENT/USD | 0.025244 | 67.43 | -0.66% | 0.90x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 6 | TON/USD ⭐ | 0.779 | 64.21 | +0.13% | 1.37x | STRONG 72/100 | HIGH 66/100 | Watch |
| 7 | PONS/USD | 0.1177 | 63.49 | +0.43% | 0.75x | MODERATE 52/100 | EXTREME 86/100 | Do nothing |
| 8 | XLM/USD | 0.12061 | 60.30 | -0.27% | 0.59x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.5753 | 56.61 | +0.07% | 0.67x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | AVAX/USD | 5.631 | 53.16 | -0.32% | 14.94x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 11 | AZTEC/USD | 0.00895 | 48.50 | +0.64% | 1.72x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 12 | AUD/USD | 0.65222 | 48.01 | +0.05% | 1.60x | MODERATE 59/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07892 | 81.83 | +1.97% | 1.29x | 5662 | STRONG 81/100 | HIGH 61/100 | Watch |
| 2 | TON/USD ⭐ | 0.779 | 69.88 | +0.13% | 1.37x | 2230 | STRONG 75/100 | HIGH 66/100 | Watch |

**Same-run overlap:** TRUST/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
