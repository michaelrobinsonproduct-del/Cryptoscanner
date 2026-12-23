# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T21:00:34.577831+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51435884388
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30f5a339768d600cff624780994cc0f99f3155ac (atomic ledger/results publication)
**Ledger generation:** 5195 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.906 | 110.493 | 94.614 | +7.93% | +0.18% | 2.54x | 3.1 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00842 | 85.040 | 71.225 | +5.38% | -0.24% | 5.98x | 11.9 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | VIRTUAL/USD | 0.3107 | 68.385 | 61.084 | +5.07% | +0.87% | 1.29x | 12.9 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1268 | 66.469 | 73.517 | +4.28% | -0.24% | 0.41x | 7.9 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.218 | 62.038 | 67.862 | +9.24% | -0.02% | 0.43x | 19.0 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.002748 | 60.952 | 72.357 | +4.61% | -0.54% | 0.13x | 7.3 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 169.0192 | 56.742 | 56.770 | +1.02% | -0.17% | 1.08x | 10.7 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | ONDO/USD | 0.16162 | 47.447 | 57.798 | +3.06% | -0.61% | 0.27x | 9.9 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.283679 | 45.665 | 41.234 | +0.25% | +0.02% | 1.43x | 2.3 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SKY/USD | 0.04474 | 38.778 | 33.776 | +0.29% | -0.38% | 1.69x | 6.7 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PONS/USD | 0.135 | 25.915 | 31.656 | +0.60% | +0.07% | 0.39x | 7.4 | 2026-12-23T21:00:26.512285+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.614 | 31.906 | +0.18% | 2.54x |
| 2 | ENA/USD | 73.517 | 0.1268 | -0.24% | 0.41x |
| 3 | PUMP/USD | 72.357 | 0.002748 | -0.54% | 0.13x |
| 4 | MON/USD | 71.225 | 0.00842 | -0.24% | 5.98x |
| 5 | RIVER/USD | 67.862 | 1.218 | -0.02% | 0.43x |
| 6 | VIRTUAL/USD | 61.084 | 0.3107 | +0.87% | 1.29x |
| 7 | ONDO/USD | 57.798 | 0.16162 | -0.61% | 0.27x |
| 8 | TAO/USD | 56.770 | 169.0192 | -0.17% | 1.08x |
| 9 | TRX/USD | 41.234 | 0.283679 | +0.02% | 1.43x |
| 10 | SKY/USD | 33.776 | 0.04474 | -0.38% | 1.69x |
| 11 | PONS/USD | 31.656 | 0.135 | +0.07% | 0.39x |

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

- Persisted scans: 5195; predictions: 50191; observations: 3137447.
- Matured sampled outcomes across 1/6/24/48h: 148004; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51435884388 · **Generation:** 5195 · **Legacy run:** 51435884388
**Main quote time:** 2026-12-23T21:00:34.577831+00:00 · **Legacy report time:** 2026-12-23T21:01:18.727036+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.906 | 110.49 | +0.18% | 2.54x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00842 | 85.04 | -0.24% | 5.98x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | VIRTUAL/USD ⭐ | 0.3107 | 68.39 | +0.87% | 1.29x | STRONG 74/100 | HIGH 66/100 | Watch |
| 4 | ENA/USD | 0.1268 | 66.47 | -0.24% | 0.41x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | RIVER/USD | 1.218 | 62.04 | -0.02% | 0.43x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 6 | PUMP/USD | 0.002748 | 60.95 | -0.54% | 0.13x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 169.0192 | 56.74 | -0.17% | 1.08x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | ONDO/USD | 0.16162 | 47.45 | -0.61% | 0.27x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.283679 | 45.66 | +0.02% | 1.43x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 10 | SKY/USD | 0.04474 | 38.78 | -0.38% | 1.69x | WEAK 39/100 | HIGH 66/100 | Watch |
| 11 | PONS/USD | 0.135 | 25.92 | +0.07% | 0.39x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.815 | 89.35 | +0.18% | 2.54x | 8978 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | VIRTUAL/USD ⭐ | 0.3107 | 62.57 | +0.87% | 1.29x | 1149 | STRONG 71/100 | HIGH 66/100 | Watch |

**Same-run overlap:** VVV/USD, VIRTUAL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
