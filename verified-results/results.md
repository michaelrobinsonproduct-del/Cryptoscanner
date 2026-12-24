# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T12:19:52.262717+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51582794183
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c20bd48b97372adfe666c523817ecfff106c3944 (atomic ledger/results publication)
**Ledger generation:** 5271 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 752.15 | 96.555 | 93.090 | +5.68% | +0.31% | 1.19x | 3.3 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1333 | 93.163 | 83.007 | +5.79% | -0.97% | 14.83x | 15.0 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.473 | 86.503 | 78.148 | +7.20% | +0.49% | 1.59x | 4.0 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.00299 | 84.463 | 83.907 | +7.09% | +0.74% | 0.69x | 10.1 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VVV/USD | 34.053 | 80.433 | 86.452 | +5.10% | +0.01% | 0.39x | 8.5 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | INJ/USD | 5.273 | 77.992 | 67.754 | +5.54% | -0.95% | 5.70x | 11.4 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | STRK/USD | 0.05958 | 76.247 | 75.415 | +8.25% | -0.02% | 1.09x | 18.5 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2495 | 75.293 | 63.368 | +1.64% | -0.49% | 2.44x | 6.2 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78897 | 74.958 | 67.783 | +1.90% | +0.22% | 1.61x | 1.0 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SOL/USD | 60.48 | 74.371 | 69.792 | +2.23% | +0.18% | 1.37x | 1.7 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1560.47 | 69.457 | 71.461 | +2.36% | +0.01% | 0.80x | 0.1 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 48199.9 | 66.515 | 72.790 | +2.54% | -0.08% | 0.41x | 0.0 | 2026-12-24T12:19:44.051568+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 93.090 | 752.15 | +0.31% | 1.19x |
| 2 | VVV/USD | 86.452 | 34.053 | +0.01% | 0.39x |
| 3 | PUMP/USD | 83.907 | 0.00299 | +0.74% | 0.69x |
| 4 | ENA/USD | 83.007 | 0.1333 | -0.97% | 14.83x |
| 5 | LIGHTER/USD | 78.148 | 2.473 | +0.49% | 1.59x |
| 6 | STRK/USD | 75.415 | 0.05958 | -0.02% | 1.09x |
| 7 | XBT/USD | 72.790 | 48199.9 | -0.08% | 0.41x |
| 8 | ETH/USD | 71.461 | 1560.47 | +0.01% | 0.80x |
| 9 | SOL/USD | 69.792 | 60.48 | +0.18% | 1.37x |
| 10 | XRP/USD | 67.783 | 0.78897 | +0.22% | 1.61x |
| 11 | INJ/USD | 67.754 | 5.273 | -0.95% | 5.70x |
| 12 | NEAR/USD | 63.368 | 2.2495 | -0.49% | 2.44x |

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

- Persisted scans: 5271; predictions: 50994; observations: 3183226.
- Matured sampled outcomes across 1/6/24/48h: 150752; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1106 (sampled only; not a success-rate estimate).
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

**Writer:** 51582794183 · **Generation:** 5271 · **Legacy run:** 51582794183
**Main quote time:** 2026-12-24T12:19:52.262717+00:00 · **Legacy report time:** 2026-12-24T12:20:32.877149+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 752.15 | 96.55 | +0.31% | 1.19x | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD | 0.1333 | 93.16 | -0.97% | 14.83x | STRONG 72/100 | HIGH 67/100 | Watch |
| 3 | LIGHTER/USD | 2.473 | 86.50 | +0.49% | 1.59x | STRONG 88/100 | HIGH 60/100 | Consider small entry |
| 4 | PUMP/USD | 0.00299 | 84.46 | +0.74% | 0.69x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 5 | VVV/USD | 34.053 | 80.43 | +0.01% | 0.39x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | INJ/USD | 5.273 | 77.99 | -0.95% | 5.70x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 7 | STRK/USD | 0.05958 | 76.25 | -0.02% | 1.09x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 8 | NEAR/USD | 2.2495 | 75.29 | -0.49% | 2.44x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD ⭐ | 0.78897 | 74.96 | +0.22% | 1.61x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 10 | SOL/USD | 60.48 | 74.37 | +0.18% | 1.37x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1560.47 | 69.46 | +0.01% | 0.80x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 48199.9 | 66.51 | -0.08% | 0.41x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78886 | 75.82 | +0.17% | 1.24x | 21907 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
