# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T23:34:18.666933+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46323595247
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 65ca62deae98772d1d0f680f4d7f4f74511ca978 (atomic ledger/results publication)
**Ledger generation:** 2368 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1164 | 88.613 | 72.297 | +9.40% | +0.26% | 3.34x | 8.6 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 733.96 | 83.305 | 66.610 | +2.05% | +0.71% | 2.31x | 5.5 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | DRV/USD | 0.36798 | 82.485 | 66.067 | +6.39% | +0.28% | 7.01x | 25.0 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.21 | 81.868 | 70.851 | +2.38% | +0.51% | 1.85x | 1.6 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 59631.5 | 76.845 | 58.630 | +0.52% | +0.64% | 2.87x | 0.0 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XDG/USD | 0.0569109 | 73.118 | 55.421 | +0.36% | +0.54% | 6.57x | 0.3 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | NIGHT/USD | 0.05404 | 73.069 | 70.568 | +2.62% | +0.49% | 1.01x | 5.6 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 70.79 | 67.908 | 57.373 | +0.44% | +0.67% | 1.72x | 1.4 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LINK/USD | 9.09572 | 62.948 | 52.093 | +0.62% | +0.45% | 1.86x | 4.4 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.442e-06 | 60.085 | 55.830 | +1.96% | +0.12% | 1.37x | 5.8 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 183.5622 | 59.577 | 58.414 | +0.97% | +0.50% | 0.86x | 6.0 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XAUT/USD | 3681.1 | 55.952 | 38.153 | +0.85% | +0.56% | 11.47x | 0.3 | 2026-11-29T23:34:10.225945+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.297 | 0.1164 | +0.26% | 3.34x |
| 2 | HYPE/USD | 70.851 | 64.21 | +0.51% | 1.85x |
| 3 | NIGHT/USD | 70.568 | 0.05404 | +0.49% | 1.01x |
| 4 | ZEC/USD | 66.610 | 733.96 | +0.71% | 2.31x |
| 5 | DRV/USD | 66.067 | 0.36798 | +0.28% | 7.01x |
| 6 | XBT/USD | 58.630 | 59631.5 | +0.64% | 2.87x |
| 7 | TAO/USD | 58.414 | 183.5622 | +0.50% | 0.86x |
| 8 | SOL/USD | 57.373 | 70.79 | +0.67% | 1.72x |
| 9 | PEPE/USD | 55.830 | 3.442e-06 | +0.12% | 1.37x |
| 10 | XDG/USD | 55.421 | 0.0569109 | +0.54% | 6.57x |
| 11 | LINK/USD | 52.093 | 9.09572 | +0.45% | 1.86x |
| 12 | XAUT/USD | 38.153 | 3681.1 | +0.56% | 11.47x |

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

- Persisted scans: 2368; predictions: 20798; observations: 1434526.
- Matured sampled outcomes across 1/6/24/48h: 53139; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46323595247 · **Generation:** 2368 · **Legacy run:** 46323595247
**Main quote time:** 2026-11-29T23:34:18.666933+00:00 · **Legacy report time:** 2026-11-29T23:35:24.217951+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1164 | 88.61 | +0.26% | 3.34x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 733.96 | 83.31 | +0.71% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DRV/USD ⭐ | 0.36798 | 82.48 | +0.28% | 7.01x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD ⭐ | 64.21 | 81.87 | +0.51% | 1.85x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 59631.5 | 76.85 | +0.64% | 2.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD | 0.0569109 | 73.12 | +0.54% | 6.57x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | NIGHT/USD ⭐ | 0.05404 | 73.07 | +0.49% | 1.01x | STRONG 82/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 70.79 | 67.91 | +0.67% | 1.72x | STRONG 79/100 | HIGH 55/100 | Watch |
| 9 | LINK/USD | 9.09572 | 62.95 | +0.45% | 1.86x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | PEPE/USD ⭐ | 3.442e-06 | 60.09 | +0.12% | 1.37x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 183.5622 | 59.58 | +0.50% | 0.86x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 12 | XAUT/USD | 3681.1 | 55.95 | +0.56% | 11.47x | STRONG 83/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.29 | 87.14 | +1.23% | 2.91x | 19222 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DRV/USD ⭐ | 0.36798 | 83.45 | +1.05% | 5.38x | 3428 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.05415 | 80.27 | +1.29% | 1.38x | 21693 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD | 0.002627 | 78.28 | +1.00% | 3.44x | 3602 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 5 | PONS/USD ⭐ | 0.1171 | 77.33 | +1.75% | 1.28x | 3186 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.449e-06 | 76.27 | +0.91% | 2.84x | 7601 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ZEC/USD ⭐ | 734.71 | 76.21 | +1.88% | 1.92x | 22084 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD ⭐ | 59716.5 | 69.18 | +0.96% | 2.67x | 136021 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PONS/USD, ZEC/USD, DRV/USD, HYPE/USD, XBT/USD, NIGHT/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
