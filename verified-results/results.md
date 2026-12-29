# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T09:08:39.773347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52487409843
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fd46864a513084a9e9dae491fcbe48acb3154f51 (atomic ledger/results publication)
**Ledger generation:** 5781 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZAMA/USD | 0.0301 | 71.005 | 57.333 | +4.01% | -0.27% | 8.52x | 3.3 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3085 | 69.731 | 57.458 | +4.83% | -0.55% | 2.54x | 16.2 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 38.088 | 65.279 | 72.634 | +3.74% | -0.86% | 0.69x | 17.0 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | KMNO/USD | 0.01876 | 60.643 | 73.580 | +6.77% | -2.40% | 0.90x | 5.3 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00041457 | 53.899 | 57.798 | +11.51% | -0.18% | 0.70x | 38.6 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 17/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.2233 | 50.645 | 59.076 | +0.78% | -0.35% | 0.33x | 2.7 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | UNI/USD | 4.6703 | 47.637 | 43.888 | +0.72% | -0.33% | 1.54x | 6.4 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5582 | 47.389 | 54.291 | +0.40% | -0.14% | 0.38x | 1.8 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.62638 | 41.728 | 44.231 | +0.60% | -0.30% | 0.90x | 3.5 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.08939 | 41.201 | 47.581 | +1.01% | -0.01% | 0.37x | 4.5 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.04584 | 38.653 | 42.221 | +0.88% | -0.24% | 0.76x | 6.5 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.286243 | 38.086 | 41.988 | +0.69% | +0.12% | 0.55x | 0.9 | 2026-12-29T09:08:32.611121+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KMNO/USD | 73.580 | 0.01876 | -2.40% | 0.90x |
| 2 | VVV/USD | 72.634 | 38.088 | -0.86% | 0.69x |
| 3 | NEAR/USD | 59.076 | 2.2233 | -0.35% | 0.33x |
| 4 | AKE/USD | 57.798 | 0.00041457 | -0.18% | 0.70x |
| 5 | GRASS/USD | 57.458 | 0.3085 | -0.55% | 2.54x |
| 6 | ZAMA/USD | 57.333 | 0.0301 | -0.27% | 8.52x |
| 7 | SUI/USD | 54.291 | 0.5582 | -0.14% | 0.38x |
| 8 | CC/USD | 47.581 | 0.08939 | -0.01% | 0.37x |
| 9 | LINK/USD | 44.231 | 7.62638 | -0.30% | 0.90x |
| 10 | UNI/USD | 43.888 | 4.6703 | -0.33% | 1.54x |
| 11 | HBAR/USD | 42.221 | 0.04584 | -0.24% | 0.76x |
| 12 | TRX/USD | 41.988 | 0.286243 | +0.12% | 0.55x |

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

- Persisted scans: 5781; predictions: 55464; observations: 3491125.
- Matured sampled outcomes across 1/6/24/48h: 168885; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52487409843 · **Generation:** 5781 · **Legacy run:** 52487409843
**Main quote time:** 2026-12-29T09:08:39.773347+00:00 · **Legacy report time:** 2026-12-29T09:09:18.118644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD | 0.0301 | 71.00 | -0.27% | 8.52x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 2 | GRASS/USD | 0.3085 | 69.73 | -0.55% | 2.54x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD | 38.088 | 65.28 | -0.86% | 0.69x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | KMNO/USD | 0.01876 | 60.64 | -2.40% | 0.90x | WEAK 35/100 | VERY_HIGH 84/100 | Do nothing |
| 5 | AKE/USD | 0.00041457 | 53.90 | -0.18% | 0.70x | WEAK 17/100 | EXTREME 93/100 | Do nothing |
| 6 | NEAR/USD | 2.2233 | 50.65 | -0.35% | 0.33x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | UNI/USD | 4.6703 | 47.64 | -0.33% | 1.54x | WEAK 44/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5582 | 47.39 | -0.14% | 0.38x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 7.62638 | 41.73 | -0.30% | 0.90x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 10 | CC/USD | 0.08939 | 41.20 | -0.01% | 0.37x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HBAR/USD | 0.04584 | 38.65 | -0.24% | 0.76x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 12 | TRX/USD | 0.286243 | 38.09 | +0.12% | 0.55x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GBP/USD | 1.28006 | 55.91 | +0.07% | 1.52x | 18872 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
