# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T22:05:21.388967+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51448023932
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 46fb84a37e385e80c5a144d72556760959a2e192 (atomic ledger/results publication)
**Ledger generation:** 5201 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.374 | 98.221 | 93.046 | +9.51% | +1.92% | 0.56x | 5.3 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | JTO/USD | 0.15894 | 84.541 | 70.201 | +7.87% | -0.13% | 10.27x | 15.1 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.1611 | 69.960 | 55.738 | +2.73% | +0.54% | 2.15x | 8.7 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.00273 | 66.997 | 64.598 | +3.92% | +1.45% | 0.52x | 11.0 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ENA/USD | 0.127 | 66.326 | 69.182 | +4.44% | +1.11% | 0.16x | 15.8 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VIRTUAL/USD | 0.3095 | 65.824 | 48.715 | +4.67% | +0.42% | 3.41x | 32.4 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | MON/USD | 0.0084 | 65.654 | 68.376 | +5.13% | +0.36% | 0.55x | 11.9 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02524 | 54.644 | 53.658 | +4.30% | +1.12% | 0.54x | 15.9 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | TAO/USD | 168.9362 | 52.406 | 55.947 | +0.97% | +0.66% | 0.32x | 11.7 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | KAS/USD | 0.02267 | 39.660 | 36.066 | +1.70% | +0.13% | 1.29x | 17.7 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TRX/USD | 0.284241 | 36.066 | 42.453 | +0.45% | +0.12% | 0.30x | 1.9 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PONS/USD | 0.1348 | 22.111 | 26.923 | +0.45% | +0.60% | 0.22x | 14.9 | 2026-12-23T22:05:14.669336+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.046 | 32.374 | +1.92% | 0.56x |
| 2 | JTO/USD | 70.201 | 0.15894 | -0.13% | 10.27x |
| 3 | ENA/USD | 69.182 | 0.127 | +1.11% | 0.16x |
| 4 | MON/USD | 68.376 | 0.0084 | +0.36% | 0.55x |
| 5 | PUMP/USD | 64.598 | 0.00273 | +1.45% | 0.52x |
| 6 | TAO/USD | 55.947 | 168.9362 | +0.66% | 0.32x |
| 7 | ONDO/USD | 55.738 | 0.1611 | +0.54% | 2.15x |
| 8 | XPL/USD | 53.658 | 0.02524 | +1.12% | 0.54x |
| 9 | VIRTUAL/USD | 48.715 | 0.3095 | +0.42% | 3.41x |
| 10 | TRX/USD | 42.453 | 0.284241 | +0.12% | 0.30x |
| 11 | KAS/USD | 36.066 | 0.02267 | +0.13% | 1.29x |
| 12 | PONS/USD | 26.923 | 0.1348 | +0.60% | 0.22x |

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

- Persisted scans: 5201; predictions: 50253; observations: 3141053.
- Matured sampled outcomes across 1/6/24/48h: 148199; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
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

**Writer:** 51448023932 · **Generation:** 5201 · **Legacy run:** 51448023932
**Main quote time:** 2026-12-23T22:05:21.388967+00:00 · **Legacy report time:** 2026-12-23T22:06:17.334731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 32.374 | 98.22 | +1.92% | 0.56x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | JTO/USD | 0.15894 | 84.54 | -0.13% | 10.27x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.1611 | 69.96 | +0.54% | 2.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD | 0.00273 | 67.00 | +1.45% | 0.52x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 5 | ENA/USD | 0.127 | 66.33 | +1.11% | 0.16x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 6 | VIRTUAL/USD ⭐ | 0.3095 | 65.82 | +0.42% | 3.41x | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 7 | MON/USD | 0.0084 | 65.65 | +0.36% | 0.55x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 8 | XPL/USD | 0.02524 | 54.64 | +1.12% | 0.54x | MODERATE 52/100 | EXTREME 88/100 | Do nothing |
| 9 | TAO/USD | 168.9362 | 52.41 | +0.66% | 0.32x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 10 | KAS/USD | 0.02267 | 39.66 | +0.13% | 1.29x | WEAK 40/100 | HIGH 66/100 | Watch |
| 11 | TRX/USD | 0.284241 | 36.07 | +0.12% | 0.30x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | PONS/USD | 0.1348 | 22.11 | +0.60% | 0.22x | WEAK 36/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VIRTUAL/USD ⭐ | 0.3096 | 68.88 | +0.42% | 3.41x | 1233 | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.1611 | 67.58 | +0.54% | 2.15x | 9851 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD, VIRTUAL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
