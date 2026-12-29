# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T17:54:41.159764+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52578861804
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e2b2840618028decc94fd987630dbc477d76ea1c (atomic ledger/results publication)
**Ledger generation:** 5833 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11465 | 117.952 | 94.766 | +7.54% | +1.64% | 28.24x | 10.5 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 862.51 | 87.194 | 91.472 | +5.57% | -1.18% | 1.16x | 5.0 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06055 | 86.525 | 82.095 | +11.10% | -0.10% | 1.49x | 14.9 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.09196 | 82.117 | 70.517 | +3.91% | -0.68% | 2.70x | 5.4 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | GENIUS/USD | 0.2045 | 77.113 | 65.983 | +8.03% | +1.63% | 1.30x | 19.6 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ZRX/USD | 0.06513 | 74.279 | 60.666 | +7.39% | -0.28% | 3.38x | 33.9 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2758 | 72.470 | 73.785 | +3.15% | -1.20% | 1.47x | 6.6 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Watch | WATCH |
| 8 | LTC/USD | 40.12 | 59.947 | 57.766 | +0.75% | -0.22% | 1.33x | 5.0 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 394.9 | 54.327 | 46.164 | +0.43% | -0.37% | 2.00x | 6.1 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CAP/USD | 0.104102 | 52.260 | 61.633 | +4.32% | -0.03% | 0.08x | 3.5 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003283 | 51.270 | 61.346 | +3.53% | -1.17% | 0.58x | 6.1 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | PEARL/USD | 1.3616 | 49.146 | 36.709 | +0.27% | -0.51% | 13.91x | 3.7 | 2026-12-29T17:54:32.567469+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.766 | 0.11465 | +1.64% | 28.24x |
| 2 | ZEC/USD | 91.472 | 862.51 | -1.18% | 1.16x |
| 3 | STRK/USD | 82.095 | 0.06055 | -0.10% | 1.49x |
| 4 | NEAR/USD | 73.785 | 2.2758 | -1.20% | 1.47x |
| 5 | CC/USD | 70.517 | 0.09196 | -0.68% | 2.70x |
| 6 | GENIUS/USD | 65.983 | 0.2045 | +1.63% | 1.30x |
| 7 | CAP/USD | 61.633 | 0.104102 | -0.03% | 0.08x |
| 8 | PENGU/USD | 61.346 | 0.003283 | -1.17% | 0.58x |
| 9 | ZRX/USD | 60.666 | 0.06513 | -0.28% | 3.38x |
| 10 | LTC/USD | 57.766 | 40.12 | -0.22% | 1.33x |
| 11 | XMR/USD | 46.164 | 394.9 | -0.37% | 2.00x |
| 12 | PEARL/USD | 36.709 | 1.3616 | -0.51% | 13.91x |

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

- Persisted scans: 5833; predictions: 56067; observations: 3522575.
- Matured sampled outcomes across 1/6/24/48h: 170709; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52578861804 · **Generation:** 5833 · **Legacy run:** 52578861804
**Main quote time:** 2026-12-29T17:54:41.159764+00:00 · **Legacy report time:** 2026-12-29T17:55:14.052563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11465 | 117.95 | +1.64% | 28.24x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 862.51 | 87.19 | -1.18% | 1.16x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 3 | STRK/USD | 0.06055 | 86.52 | -0.10% | 1.49x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | CC/USD ⭐ | 0.09196 | 82.12 | -0.68% | 2.70x | STRONG 81/100 | HIGH 61/100 | Watch |
| 5 | GENIUS/USD | 0.2045 | 77.11 | +1.63% | 1.30x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 6 | ZRX/USD | 0.06513 | 74.28 | -0.28% | 3.38x | MODERATE 57/100 | VERY_HIGH 78/100 | Watch |
| 7 | NEAR/USD | 2.2758 | 72.47 | -1.20% | 1.47x | MODERATE 56/100 | HIGH 65/100 | Watch |
| 8 | LTC/USD | 40.12 | 59.95 | -0.22% | 1.33x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 394.9 | 54.33 | -0.37% | 2.00x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | CAP/USD | 0.104102 | 52.26 | -0.03% | 0.08x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | PENGU/USD | 0.003283 | 51.27 | -1.17% | 0.58x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | PEARL/USD | 1.3616 | 49.15 | -0.51% | 13.91x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11462 | 94.92 | +0.64% | 28.87x | 10981 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09174 | 93.63 | +0.11% | 2.27x | 13692 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
