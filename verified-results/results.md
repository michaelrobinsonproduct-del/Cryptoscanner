# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T23:55:42.324666+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51467097895
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ef3137d3a958b5b00f6dc34a9095836356b32837 (atomic ledger/results publication)
**Ledger generation:** 5210 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.292 | 103.874 | 88.552 | +9.23% | +0.16% | 2.45x | 8.4 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | KAT/USD | 0.002386 | 61.409 | 47.455 | +2.93% | -0.21% | 31.16x | 8.4 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.838 | 58.278 | 41.732 | +0.45% | +0.31% | 2.91x | 3.4 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.16205 | 56.264 | 58.303 | +3.33% | +0.48% | 0.56x | 8.0 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.126 | 56.182 | 60.329 | +3.62% | -0.40% | 0.78x | 15.9 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | TAO/USD | 168.2217 | 51.000 | 56.596 | +0.54% | +0.11% | 0.38x | 4.4 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRX/USD | 0.284007 | 42.956 | 41.987 | +0.37% | -0.04% | 1.11x | 2.2 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | PENGU/USD | 0.003263 | 28.987 | 35.245 | +0.99% | +0.21% | 0.27x | 6.1 | 2026-12-23T23:55:34.576252+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.552 | 32.292 | +0.16% | 2.45x |
| 2 | ENA/USD | 60.329 | 0.126 | -0.40% | 0.78x |
| 3 | ONDO/USD | 58.303 | 0.16205 | +0.48% | 0.56x |
| 4 | TAO/USD | 56.596 | 168.2217 | +0.11% | 0.38x |
| 5 | KAT/USD | 47.455 | 0.002386 | -0.21% | 31.16x |
| 6 | TRX/USD | 41.987 | 0.284007 | -0.04% | 1.11x |
| 7 | AVAX/USD | 41.732 | 5.838 | +0.31% | 2.91x |
| 8 | PENGU/USD | 35.245 | 0.003263 | +0.21% | 0.27x |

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

- Persisted scans: 5210; predictions: 50353; observations: 3146466.
- Matured sampled outcomes across 1/6/24/48h: 148557; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51467097895 · **Generation:** 5210 · **Legacy run:** 51467097895
**Main quote time:** 2026-12-23T23:55:42.324666+00:00 · **Legacy report time:** 2026-12-23T23:56:43.491109+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.292 | 103.87 | +0.16% | 2.45x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | KAT/USD | 0.002386 | 61.41 | -0.21% | 31.16x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 3 | AVAX/USD | 5.838 | 58.28 | +0.31% | 2.91x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | ONDO/USD | 0.16205 | 56.26 | +0.48% | 0.56x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD | 0.126 | 56.18 | -0.40% | 0.78x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | TAO/USD | 168.2217 | 51.00 | +0.11% | 0.38x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRX/USD | 0.284007 | 42.96 | -0.04% | 1.11x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 8 | PENGU/USD | 0.003263 | 28.99 | +0.21% | 0.27x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.307 | 86.93 | +0.16% | 2.45x | 8359 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
