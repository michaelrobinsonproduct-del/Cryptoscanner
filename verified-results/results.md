# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T16:28:56.961687+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51108864507
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69e39da30b6c2bcdba2605e47f0f2e93e868eb5c (atomic ledger/results publication)
**Ledger generation:** 5041 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10512 | 91.157 | 93.801 | +9.06% | -0.08% | 0.77x | 12.4 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05039 | 69.223 | 53.325 | +3.49% | +0.18% | 3.82x | 17.9 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 29.248 | 64.599 | 46.347 | +0.48% | +0.65% | 4.85x | 7.5 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BLESS/USD | 0.009554 | 63.251 | 56.595 | +5.91% | -0.86% | 2.10x | 31.5 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.08395 | 61.149 | 71.808 | +4.60% | -0.72% | 0.29x | 3.6 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 45276.1 | 57.218 | 59.318 | +0.62% | -0.29% | 0.94x | 0.0 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.72564 | 53.896 | 56.598 | +3.00% | -0.60% | 1.03x | 15.4 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | ONDO/USD | 0.14928 | 49.478 | 54.878 | +1.08% | -1.38% | 1.15x | 15.4 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 9 | FIGHT/USD | 0.03088 | 49.033 | 54.252 | +5.11% | -0.23% | 0.59x | 32.3 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 20/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | LTC/USD | 41.77 | 45.377 | 48.883 | +0.26% | -0.48% | 0.89x | 4.8 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.278901 | 41.671 | 50.008 | +0.52% | -0.15% | 0.24x | 0.0 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DCR/USD | 7.471 | 39.467 | 46.660 | +2.34% | -0.13% | 0.35x | 1.3 | 2026-12-22T16:28:51.018076+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.801 | 0.10512 | -0.08% | 0.77x |
| 2 | CC/USD | 71.808 | 0.08395 | -0.72% | 0.29x |
| 3 | XBT/USD | 59.318 | 45276.1 | -0.29% | 0.94x |
| 4 | DGAI/USD | 56.598 | 0.72564 | -0.60% | 1.03x |
| 5 | BLESS/USD | 56.595 | 0.009554 | -0.86% | 2.10x |
| 6 | ONDO/USD | 54.878 | 0.14928 | -1.38% | 1.15x |
| 7 | FIGHT/USD | 54.252 | 0.03088 | -0.23% | 0.59x |
| 8 | STRK/USD | 53.325 | 0.05039 | +0.18% | 3.82x |
| 9 | TRX/USD | 50.008 | 0.278901 | -0.15% | 0.24x |
| 10 | LTC/USD | 48.883 | 41.77 | -0.48% | 0.89x |
| 11 | DCR/USD | 46.660 | 7.471 | -0.13% | 0.35x |
| 12 | VVV/USD | 46.347 | 29.248 | +0.65% | 4.85x |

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

- Persisted scans: 5041; predictions: 49137; observations: 3045166.
- Matured sampled outcomes across 1/6/24/48h: 143652; gap abstentions: 49053. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51108864507 · **Generation:** 5041 · **Legacy run:** 51108864507
**Main quote time:** 2026-12-22T16:28:56.961687+00:00 · **Legacy report time:** 2026-12-22T16:29:48.536268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10512 | 91.16 | -0.08% | 0.77x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05039 | 69.22 | +0.18% | 3.82x | STRONG 85/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 29.248 | 64.60 | +0.65% | 4.85x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | BLESS/USD | 0.009554 | 63.25 | -0.86% | 2.10x | MODERATE 52/100 | EXTREME 85/100 | Do nothing |
| 5 | CC/USD | 0.08395 | 61.15 | -0.72% | 0.29x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 45276.1 | 57.22 | -0.29% | 0.94x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | DGAI/USD | 0.72564 | 53.90 | -0.60% | 1.03x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | ONDO/USD | 0.14928 | 49.48 | -1.38% | 1.15x | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing |
| 9 | FIGHT/USD | 0.03088 | 49.03 | -0.23% | 0.59x | WEAK 20/100 | EXTREME 93/100 | Do nothing |
| 10 | LTC/USD | 41.77 | 45.38 | -0.48% | 0.89x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 11 | TRX/USD | 0.278901 | 41.67 | -0.15% | 0.24x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DCR/USD | 7.471 | 39.47 | -0.13% | 0.35x | WEAK 25/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05051 | 80.11 | +0.18% | 3.82x | 4650 | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | PEARL/USD | 1.4569 | 64.03 | +1.23% | 1.05x | 6904 | MODERATE 67/100 | HIGH 67/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
