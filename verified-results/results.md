# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T20:17:36.175459+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50534013158
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5091e691498f6259663a7b7afad15b609fd4bc28 (atomic ledger/results publication)
**Ledger generation:** 4713 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1269 | 100.064 | 85.064 | +5.49% | +0.00% | 2.52x | 7.9 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 175.8918 | 94.431 | 96.222 | +7.10% | -0.59% | 1.11x | 7.6 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 370.17 | 91.087 | 76.155 | +3.41% | -0.01% | 3.38x | 5.4 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03811 | 88.545 | 87.733 | +6.22% | -0.03% | 1.09x | 2.6 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 59.58 | 79.755 | 77.094 | +3.28% | -0.28% | 1.41x | 1.7 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78718 | 76.940 | 70.508 | +2.22% | -0.27% | 1.78x | 0.1 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1541.96 | 74.176 | 67.612 | +1.81% | +0.02% | 1.65x | 0.1 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 43.58 | 74.012 | 82.864 | +4.31% | +0.00% | 0.11x | 4.6 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 4.123e-06 | 73.624 | 80.357 | +4.14% | -0.34% | 0.50x | 7.3 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 46855.8 | 68.496 | 72.692 | +2.53% | -0.00% | 0.58x | 0.0 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.70381 | 65.763 | 71.309 | +11.58% | -1.38% | 1.13x | 12.0 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5993 | 53.874 | 64.477 | +1.47% | -0.28% | 0.08x | 1.7 | 2026-12-19T20:17:28.716060+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.222 | 175.8918 | -0.59% | 1.11x |
| 2 | NIGHT/USD | 87.733 | 0.03811 | -0.03% | 1.09x |
| 3 | ENA/USD | 85.064 | 0.1269 | +0.00% | 2.52x |
| 4 | LTC/USD | 82.864 | 43.58 | +0.00% | 0.11x |
| 5 | PEPE/USD | 80.357 | 4.123e-06 | -0.34% | 0.50x |
| 6 | SOL/USD | 77.094 | 59.58 | -0.28% | 1.41x |
| 7 | XMR/USD | 76.155 | 370.17 | -0.01% | 3.38x |
| 8 | XBT/USD | 72.692 | 46855.8 | -0.00% | 0.58x |
| 9 | MORPHO/USD | 71.309 | 1.70381 | -1.38% | 1.13x |
| 10 | XRP/USD | 70.508 | 0.78718 | -0.27% | 1.78x |
| 11 | ETH/USD | 67.612 | 1541.96 | +0.02% | 1.65x |
| 12 | SUI/USD | 64.477 | 0.5993 | -0.28% | 0.08x |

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

- Persisted scans: 4713; predictions: 46420; observations: 2847937.
- Matured sampled outcomes across 1/6/24/48h: 136822; gap abstentions: 44906. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50534013158 · **Generation:** 4713 · **Legacy run:** 50534013158
**Main quote time:** 2026-12-19T20:17:36.175459+00:00 · **Legacy report time:** 2026-12-19T20:18:14.914843+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1269 | 100.06 | +0.00% | 2.52x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD | 175.8918 | 94.43 | -0.59% | 1.11x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD | 370.17 | 91.09 | -0.01% | 3.38x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.03811 | 88.54 | -0.03% | 1.09x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 59.58 | 79.75 | -0.28% | 1.41x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78718 | 76.94 | -0.27% | 1.78x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1541.96 | 74.18 | +0.02% | 1.65x | STRONG 72/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 43.58 | 74.01 | +0.00% | 0.11x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 4.123e-06 | 73.62 | -0.34% | 0.50x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 46855.8 | 68.50 | -0.00% | 0.58x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | MORPHO/USD | 1.70381 | 65.76 | -1.38% | 1.13x | WEAK 38/100 | VERY_HIGH 83/100 | Do nothing |
| 12 | SUI/USD | 0.5993 | 53.87 | -0.28% | 0.08x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
