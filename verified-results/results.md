# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T19:18:56.769531+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51146246697
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0e4f5fce73350978d3772280aa115cae1ff1adaa (atomic ledger/results publication)
**Ledger generation:** 5057 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10519 | 113.198 | 99.524 | +9.13% | -0.27% | 3.36x | 1.0 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15252 | 68.944 | 71.707 | +3.28% | +0.25% | 0.60x | 12.5 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRX/USD | 0.278925 | 66.052 | 50.519 | +0.53% | +0.11% | 3.54x | 1.2 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 45147.2 | 66.036 | 57.313 | +0.33% | -0.20% | 1.97x | 0.0 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.08258 | 53.176 | 62.202 | +2.89% | -1.02% | 0.61x | 1.2 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | MON/USD | 0.00777 | 52.003 | 53.031 | +4.58% | +0.13% | 0.83x | 25.7 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.7156 | 48.581 | 49.299 | +1.58% | -0.01% | 0.93x | 9.9 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | STRK/USD | 0.04914 | 46.803 | 35.025 | +0.92% | -0.16% | 2.26x | 18.3 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.424 | 41.574 | 36.491 | +0.35% | +0.42% | 1.30x | 5.6 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 10 | W/USD | 0.006218 | 40.597 | 36.431 | +1.57% | +0.18% | 1.33x | 11.3 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | DCR/USD | 7.424 | 36.711 | 39.494 | +1.70% | -0.07% | 0.76x | 6.7 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.096478 | 25.884 | 34.987 | +1.02% | -0.14% | 0.16x | 11.1 | 2026-12-22T19:18:49.026840+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 99.524 | 0.10519 | -0.27% | 3.36x |
| 2 | ONDO/USD | 71.707 | 0.15252 | +0.25% | 0.60x |
| 3 | CC/USD | 62.202 | 0.08258 | -1.02% | 0.61x |
| 4 | XBT/USD | 57.313 | 45147.2 | -0.20% | 1.97x |
| 5 | MON/USD | 53.031 | 0.00777 | +0.13% | 0.83x |
| 6 | TRX/USD | 50.519 | 0.278925 | +0.11% | 3.54x |
| 7 | DGAI/USD | 49.299 | 0.7156 | -0.01% | 0.93x |
| 8 | DCR/USD | 39.494 | 7.424 | -0.07% | 0.76x |
| 9 | PEARL/USD | 36.491 | 1.424 | +0.42% | 1.30x |
| 10 | W/USD | 36.431 | 0.006218 | +0.18% | 1.33x |
| 11 | STRK/USD | 35.025 | 0.04914 | -0.16% | 2.26x |
| 12 | CAP/USD | 34.987 | 0.096478 | -0.14% | 0.16x |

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

- Persisted scans: 5057; predictions: 49309; observations: 3054662.
- Matured sampled outcomes across 1/6/24/48h: 144128; gap abstentions: 49169. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1007 (sampled only; not a success-rate estimate).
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

**Writer:** 51146246697 · **Generation:** 5057 · **Legacy run:** 51146246697
**Main quote time:** 2026-12-22T19:18:56.769531+00:00 · **Legacy report time:** 2026-12-22T19:19:50.305337+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10519 | 113.20 | -0.27% | 3.36x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD | 0.15252 | 68.94 | +0.25% | 0.60x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRX/USD ⭐ | 0.278925 | 66.05 | +0.11% | 3.54x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 45147.2 | 66.04 | -0.20% | 1.97x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.08258 | 53.18 | -1.02% | 0.61x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | MON/USD | 0.00777 | 52.00 | +0.13% | 0.83x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 7 | DGAI/USD | 0.7156 | 48.58 | -0.01% | 0.93x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 8 | STRK/USD | 0.04914 | 46.80 | -0.16% | 2.26x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 9 | PEARL/USD | 1.424 | 41.57 | +0.42% | 1.30x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 10 | W/USD | 0.006218 | 40.60 | +0.18% | 1.33x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 11 | DCR/USD | 7.424 | 36.71 | -0.07% | 0.76x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | CAP/USD | 0.096478 | 25.88 | -0.14% | 0.16x | WEAK 13/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.278982 | 61.47 | +0.11% | 3.54x | 5457 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
