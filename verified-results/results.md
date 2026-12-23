# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T19:59:37.623589+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51424254478
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 53275041a20bf28ef743b285ad0809d0ac2a2ac9 (atomic ledger/results publication)
**Ledger generation:** 5189 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002829 | 117.547 | 82.888 | +7.69% | +3.93% | 8.15x | 7.1 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 31.026 | 78.353 | 83.246 | +4.95% | +0.29% | 0.37x | 8.7 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16303 | 70.848 | 64.730 | +3.96% | +0.83% | 1.20x | 11.0 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1275 | 66.982 | 74.938 | +4.85% | +0.23% | 0.09x | 15.7 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2553 | 46.403 | 50.486 | +2.49% | -0.24% | 0.71x | 7.8 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | VIRTUAL/USD | 0.3053 | 42.459 | 49.776 | +3.25% | +0.03% | 0.25x | 9.8 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02287 | 39.720 | 43.756 | +2.60% | +0.31% | 0.44x | 17.5 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XTEN/USD | 0.1696 | 36.787 | 24.139 | +1.56% | -0.47% | 2.97x | 35.4 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | CT/USD | 0.1543 | 32.070 | 39.855 | +2.59% | +0.13% | 0.16x | 19.5 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.00324 | 25.541 | 29.666 | +0.28% | +0.62% | 0.28x | 9.3 | 2026-12-23T19:59:29.498057+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 83.246 | 31.026 | +0.29% | 0.37x |
| 2 | PUMP/USD | 82.888 | 0.002829 | +3.93% | 8.15x |
| 3 | ENA/USD | 74.938 | 0.1275 | +0.23% | 0.09x |
| 4 | ONDO/USD | 64.730 | 0.16303 | +0.83% | 1.20x |
| 5 | WLD/USD | 50.486 | 0.2553 | -0.24% | 0.71x |
| 6 | VIRTUAL/USD | 49.776 | 0.3053 | +0.03% | 0.25x |
| 7 | KAS/USD | 43.756 | 0.02287 | +0.31% | 0.44x |
| 8 | CT/USD | 39.855 | 0.1543 | +0.13% | 0.16x |
| 9 | PENGU/USD | 29.666 | 0.00324 | +0.62% | 0.28x |
| 10 | XTEN/USD | 24.139 | 0.1696 | -0.47% | 2.97x |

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

- Persisted scans: 5189; predictions: 50130; observations: 3133841.
- Matured sampled outcomes across 1/6/24/48h: 147826; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51424254478 · **Generation:** 5189 · **Legacy run:** 51424254478
**Main quote time:** 2026-12-23T19:59:37.623589+00:00 · **Legacy report time:** 2026-12-23T20:00:16.276342+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002829 | 117.55 | +3.93% | 8.15x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | VVV/USD | 31.026 | 78.35 | +0.29% | 0.37x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 3 | ONDO/USD | 0.16303 | 70.85 | +0.83% | 1.20x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 4 | ENA/USD | 0.1275 | 66.98 | +0.23% | 0.09x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 5 | WLD/USD | 0.2553 | 46.40 | -0.24% | 0.71x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | VIRTUAL/USD | 0.3053 | 42.46 | +0.03% | 0.25x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |
| 7 | KAS/USD | 0.02287 | 39.72 | +0.31% | 0.44x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 8 | XTEN/USD | 0.1696 | 36.79 | -0.47% | 2.97x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 9 | CT/USD | 0.1543 | 32.07 | +0.13% | 0.16x | WEAK 31/100 | EXTREME 88/100 | Do nothing |
| 10 | PENGU/USD | 0.00324 | 25.54 | +0.62% | 0.28x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002844 | 92.90 | +5.00% | 8.99x | 5785 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
