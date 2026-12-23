# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T19:49:10.397779+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51422276496
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 11ed73f5324e073b67c24da03c3f9c5760aeed05 (atomic ledger/results publication)
**Ledger generation:** 5188 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.952 | 77.604 | 81.263 | +4.70% | +0.62% | 0.32x | 9.7 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | MON/USD | 0.00827 | 76.268 | 59.024 | +3.50% | +0.49% | 2.48x | 12.1 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002712 | 67.854 | 59.106 | +3.24% | +1.50% | 1.12x | 7.4 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1275 | 66.990 | 74.669 | +4.85% | +0.23% | 0.11x | 15.7 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | KAS/USD | 0.0228 | 63.839 | 41.525 | +2.29% | +1.46% | 3.12x | 17.5 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.16143 | 58.589 | 59.278 | +2.94% | +0.48% | 0.69x | 7.4 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.68 | 49.513 | 55.896 | +0.34% | +0.38% | 0.17x | 2.9 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | VIRTUAL/USD | 0.305 | 45.823 | 49.041 | +3.15% | +0.49% | 0.43x | 9.9 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2533 | 39.235 | 46.741 | +1.69% | -0.16% | 0.33x | 3.9 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.3848 | 37.534 | 40.728 | +0.27% | +0.15% | 0.61x | 2.7 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XTEN/USD | 0.1696 | 29.377 | 35.963 | +1.56% | -0.12% | 0.40x | 11.8 | 2026-12-23T19:49:01.827967+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 81.263 | 30.952 | +0.62% | 0.32x |
| 2 | ENA/USD | 74.669 | 0.1275 | +0.23% | 0.11x |
| 3 | ONDO/USD | 59.278 | 0.16143 | +0.48% | 0.69x |
| 4 | PUMP/USD | 59.106 | 0.002712 | +1.50% | 1.12x |
| 5 | MON/USD | 59.024 | 0.00827 | +0.49% | 2.48x |
| 6 | HYPE/USD | 55.896 | 68.68 | +0.38% | 0.17x |
| 7 | VIRTUAL/USD | 49.041 | 0.305 | +0.49% | 0.43x |
| 8 | WLD/USD | 46.741 | 0.2533 | -0.16% | 0.33x |
| 9 | KAS/USD | 41.525 | 0.0228 | +1.46% | 3.12x |
| 10 | UNI/USD | 40.728 | 4.3848 | +0.15% | 0.61x |
| 11 | XTEN/USD | 35.963 | 0.1696 | -0.12% | 0.40x |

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

- Persisted scans: 5188; predictions: 50120; observations: 3133240.
- Matured sampled outcomes across 1/6/24/48h: 147797; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51422276496 · **Generation:** 5188 · **Legacy run:** 51422276496
**Main quote time:** 2026-12-23T19:49:10.397779+00:00 · **Legacy report time:** 2026-12-23T19:49:51.455650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.952 | 77.60 | +0.62% | 0.32x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 2 | MON/USD ⭐ | 0.00827 | 76.27 | +0.49% | 2.48x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002712 | 67.85 | +1.50% | 1.12x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | ENA/USD | 0.1275 | 66.99 | +0.23% | 0.11x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 5 | KAS/USD ⭐ | 0.0228 | 63.84 | +1.46% | 3.12x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 6 | ONDO/USD | 0.16143 | 58.59 | +0.48% | 0.69x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 68.68 | 49.51 | +0.38% | 0.17x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | VIRTUAL/USD | 0.305 | 45.82 | +0.49% | 0.43x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 9 | WLD/USD | 0.2533 | 39.24 | -0.16% | 0.33x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | UNI/USD | 4.3848 | 37.53 | +0.15% | 0.61x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 11 | XTEN/USD | 0.1696 | 29.38 | -0.12% | 0.40x | WEAK 15/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002767 | 81.42 | +1.50% | 1.12x | 5482 | STRONG 81/100 | HIGH 68/100 | Watch |
| 2 | MON/USD ⭐ | 0.00827 | 77.76 | +0.49% | 2.48x | 7472 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | KAS/USD ⭐ | 0.02284 | 66.57 | +1.46% | 3.12x | 2910 | STRONG 88/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, PUMP/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
