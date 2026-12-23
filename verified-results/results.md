# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T20:29:13.855542+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51429183736
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3fca21a9b6a1eae0dd5f4a78e742bb6584e92148 (atomic ledger/results publication)
**Ledger generation:** 5192 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.374 | 106.185 | 91.105 | +6.13% | +0.02% | 2.74x | 8.0 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1265 | 78.910 | 68.221 | +4.03% | -0.86% | 8.32x | 15.8 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002764 | 76.858 | 76.792 | +5.22% | -0.29% | 1.15x | 7.2 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PLUME/USD | 0.00801 | 57.607 | 42.607 | +2.56% | +0.00% | 5.25x | 12.5 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | VIRTUAL/USD | 0.3055 | 56.596 | 46.934 | +3.31% | -0.13% | 2.03x | 16.4 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02274 | 54.622 | 43.765 | +2.02% | -0.83% | 3.30x | 8.8 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.16079 | 53.963 | 56.026 | +2.53% | -0.96% | 1.28x | 6.8 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02431 | 46.513 | 32.333 | +0.45% | -0.16% | 5.44x | 4.1 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2541 | 41.851 | 45.045 | +2.01% | -0.20% | 0.78x | 11.8 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | XTEN/USD | 0.1701 | 18.026 | 26.139 | +1.86% | -0.06% | 0.22x | 35.4 | 2026-12-23T20:29:08.101429+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.105 | 31.374 | +0.02% | 2.74x |
| 2 | PUMP/USD | 76.792 | 0.002764 | -0.29% | 1.15x |
| 3 | ENA/USD | 68.221 | 0.1265 | -0.86% | 8.32x |
| 4 | ONDO/USD | 56.026 | 0.16079 | -0.96% | 1.28x |
| 5 | VIRTUAL/USD | 46.934 | 0.3055 | -0.13% | 2.03x |
| 6 | WLD/USD | 45.045 | 0.2541 | -0.20% | 0.78x |
| 7 | KAS/USD | 43.765 | 0.02274 | -0.83% | 3.30x |
| 8 | PLUME/USD | 42.607 | 0.00801 | +0.00% | 5.25x |
| 9 | XPL/USD | 32.333 | 0.02431 | -0.16% | 5.44x |
| 10 | XTEN/USD | 26.139 | 0.1701 | -0.06% | 0.22x |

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

- Persisted scans: 5192; predictions: 50161; observations: 3135644.
- Matured sampled outcomes across 1/6/24/48h: 147931; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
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

**Writer:** 51429183736 · **Generation:** 5192 · **Legacy run:** 51429183736
**Main quote time:** 2026-12-23T20:29:13.855542+00:00 · **Legacy report time:** 2026-12-23T20:30:13.017259+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.374 | 106.19 | +0.02% | 2.74x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD | 0.1265 | 78.91 | -0.86% | 8.32x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | PUMP/USD | 0.002764 | 76.86 | -0.29% | 1.15x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | PLUME/USD ⭐ | 0.00801 | 57.61 | +0.00% | 5.25x | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 5 | VIRTUAL/USD | 0.3055 | 56.60 | -0.13% | 2.03x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 6 | KAS/USD | 0.02274 | 54.62 | -0.83% | 3.30x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 7 | ONDO/USD | 0.16079 | 53.96 | -0.96% | 1.28x | WEAK 37/100 | HIGH 61/100 | Watch |
| 8 | XPL/USD | 0.02431 | 46.51 | -0.16% | 5.44x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 9 | WLD/USD | 0.2541 | 41.85 | -0.20% | 0.78x | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | XTEN/USD | 0.1701 | 18.03 | -0.06% | 0.22x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.44 | 95.24 | +0.41% | 1.67x | 9349 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PLUME/USD ⭐ | 0.00801 | 44.57 | +0.12% | 3.69x | 590 | STRONG 72/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, PLUME/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
