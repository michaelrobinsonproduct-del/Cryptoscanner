# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T11:31:51.784680+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50790809119
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fe973e507c73a6bc525f04e0e4f03542540f3163 (atomic ledger/results publication)
**Ledger generation:** 4878 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3398 | 86.996 | 64.022 | +8.95% | +2.50% | 2.05x | 23.6 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | AUD/USD | 0.64861 | 54.977 | 40.046 | +0.34% | -0.01% | 2.74x | 1.1 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DRIFT/USD | 0.006174 | 51.812 | 47.177 | +4.63% | +1.23% | 0.85x | 32.5 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | INJ/USD | 4.919 | 50.548 | 35.650 | +0.39% | -0.02% | 8.44x | 6.1 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6814 | 38.855 | 29.288 | +2.10% | -0.61% | 2.26x | 35.3 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 3.8309 | 28.970 | 38.778 | +1.68% | -0.22% | 0.13x | 12.8 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | WEAK 14/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00040073 | 23.104 | 28.293 | +1.20% | -0.32% | 0.64x | 23.7 | 2026-12-21T11:31:48.298677+00:00 | Not calibrated | WEAK 7/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 64.022 | 0.3398 | +2.50% | 2.05x |
| 2 | DRIFT/USD | 47.177 | 0.006174 | +1.23% | 0.85x |
| 3 | AUD/USD | 40.046 | 0.64861 | -0.01% | 2.74x |
| 4 | PIEVERSE/USD | 38.778 | 3.8309 | -0.22% | 0.13x |
| 5 | INJ/USD | 35.650 | 4.919 | -0.02% | 8.44x |
| 6 | PROS/USD | 29.288 | 0.6814 | -0.61% | 2.26x |
| 7 | AKE/USD | 28.293 | 0.00040073 | -0.32% | 0.64x |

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

- Persisted scans: 4878; predictions: 47791; observations: 2947432.
- Matured sampled outcomes across 1/6/24/48h: 140889; gap abstentions: 47275. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50790809119 · **Generation:** 4878 · **Legacy run:** 50790809119
**Main quote time:** 2026-12-21T11:31:51.784680+00:00 · **Legacy report time:** 2026-12-21T11:32:21.972381+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3398 | 87.00 | +2.50% | 2.05x | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 2 | AUD/USD | 0.64861 | 54.98 | -0.01% | 2.74x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | DRIFT/USD | 0.006174 | 51.81 | +1.23% | 0.85x | MODERATE 46/100 | EXTREME 86/100 | Do nothing |
| 4 | INJ/USD | 4.919 | 50.55 | -0.02% | 8.44x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 5 | PROS/USD | 0.6814 | 38.85 | -0.61% | 2.26x | WEAK 34/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | PIEVERSE/USD | 3.8309 | 28.97 | -0.22% | 0.13x | WEAK 14/100 | EXTREME 87/100 | Do nothing |
| 7 | AKE/USD | 0.00040073 | 23.10 | -0.32% | 0.64x | WEAK 7/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3392 | 75.45 | +2.50% | 2.05x | 1833 | STRONG 88/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ENSO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
