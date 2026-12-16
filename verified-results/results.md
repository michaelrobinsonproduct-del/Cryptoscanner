# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T17:24:47.338967+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49857600126
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ffb8c1dd506cb4d70670687b38b78d8516566fd (atomic ledger/results publication)
**Ledger generation:** 4404 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 147.1586 | 77.407 | 63.923 | +1.90% | -0.30% | 4.77x | 8.8 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | WLD/USD | 0.1956 | 77.347 | 62.604 | +5.05% | -0.05% | 6.90x | 10.2 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 23.742 | 63.257 | 65.712 | +3.15% | -0.79% | 1.15x | 10.1 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.53e-06 | 52.209 | 58.431 | +2.11% | -1.01% | 0.88x | 2.8 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 62.39 | 51.345 | 58.261 | +0.58% | +0.27% | 0.17x | 1.6 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | FARTCOIN/USD | 0.05994 | 48.689 | 55.220 | +3.06% | -1.21% | 0.95x | 8.3 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | POL/USD | 0.05703 | 45.090 | 33.916 | +0.65% | -0.77% | 4.41x | 7.0 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7846 | 37.158 | 52.439 | +3.51% | -1.45% | 0.20x | 15.3 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 19/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.023606 | 35.007 | 53.459 | +4.10% | -2.08% | 0.20x | 12.3 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 18/100 | EXTREME 98/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.0968 | 31.311 | 36.642 | +0.41% | -0.62% | 0.77x | 20.7 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003075 | 27.591 | 37.066 | +1.35% | -0.93% | 0.52x | 9.8 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | OP/USD | 0.06095 | 27.258 | 37.738 | +1.38% | -0.97% | 0.44x | 8.2 | 2026-12-16T17:24:40.621542+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.712 | 23.742 | -0.79% | 1.15x |
| 2 | TAO/USD | 63.923 | 147.1586 | -0.30% | 4.77x |
| 3 | WLD/USD | 62.604 | 0.1956 | -0.05% | 6.90x |
| 4 | PEPE/USD | 58.431 | 3.53e-06 | -1.01% | 0.88x |
| 5 | HYPE/USD | 58.261 | 62.39 | +0.27% | 0.17x |
| 6 | FARTCOIN/USD | 55.220 | 0.05994 | -1.21% | 0.95x |
| 7 | SENT/USD | 53.459 | 0.023606 | -2.08% | 0.20x |
| 8 | TRUMP/USD | 52.439 | 0.7846 | -1.45% | 0.20x |
| 9 | OP/USD | 37.738 | 0.06095 | -0.97% | 0.44x |
| 10 | PENGU/USD | 37.066 | 0.003075 | -0.93% | 0.52x |
| 11 | ENA/USD | 36.642 | 0.0968 | -0.62% | 0.77x |
| 12 | POL/USD | 33.916 | 0.05703 | -0.77% | 4.41x |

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

- Persisted scans: 4404; predictions: 42736; observations: 2662457.
- Matured sampled outcomes across 1/6/24/48h: 125728; gap abstentions: 40123. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49857600126 · **Generation:** 4404 · **Legacy run:** 49857600126
**Main quote time:** 2026-12-16T17:24:47.338967+00:00 · **Legacy report time:** 2026-12-16T17:25:20.516504+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 147.1586 | 77.41 | -0.30% | 4.77x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | WLD/USD | 0.1956 | 77.35 | -0.05% | 6.90x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD | 23.742 | 63.26 | -0.79% | 1.15x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 4 | PEPE/USD | 3.53e-06 | 52.21 | -1.01% | 0.88x | WEAK 31/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | HYPE/USD | 62.39 | 51.34 | +0.27% | 0.17x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | FARTCOIN/USD | 0.05994 | 48.69 | -1.21% | 0.95x | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | POL/USD | 0.05703 | 45.09 | -0.77% | 4.41x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 8 | TRUMP/USD | 0.7846 | 37.16 | -1.45% | 0.20x | WEAK 19/100 | EXTREME 91/100 | Do nothing |
| 9 | SENT/USD | 0.023606 | 35.01 | -2.08% | 0.20x | WEAK 18/100 | EXTREME 98/100 | Do nothing |
| 10 | ENA/USD | 0.0968 | 31.31 | -0.62% | 0.77x | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | PENGU/USD | 0.003075 | 27.59 | -0.93% | 0.52x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | OP/USD | 0.06095 | 27.26 | -0.97% | 0.44x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WIF/USD | 0.1039 | 65.38 | +0.29% | 1.62x | 1562 | STRONG 73/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
