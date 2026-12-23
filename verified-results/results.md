# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T17:59:56.722837+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51399961415
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 742283330938e6355669f2315201154e4002c2d0 (atomic ledger/results publication)
**Ledger generation:** 5179 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2646 | 99.280 | 75.818 | +6.22% | +1.69% | 3.24x | 7.6 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1271 | 90.627 | 73.215 | +4.52% | +1.12% | 2.18x | 7.9 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 30.445 | 89.473 | 71.142 | +2.99% | +0.67% | 3.93x | 3.3 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | RIVER/USD | 1.2445 | 67.453 | 68.929 | +11.61% | -0.21% | 0.96x | 16.8 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.284093 | 52.254 | 41.166 | +0.40% | +0.30% | 1.96x | 2.0 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | MON/USD | 0.00823 | 45.419 | 56.758 | +3.00% | -0.60% | 0.17x | 12.2 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | KAS/USD | 0.02264 | 34.205 | 39.584 | +1.57% | +0.44% | 0.24x | 13.3 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XTEN/USD | 0.1676 | 30.216 | 15.514 | +0.36% | -0.06% | 3.20x | 35.9 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.0244 | 29.618 | 32.876 | +0.83% | +0.78% | 0.28x | 8.2 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.333 | 28.756 | 33.624 | +0.39% | -0.51% | 0.77x | 8.6 | 2026-12-23T17:59:50.479536+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 75.818 | 0.2646 | +1.69% | 3.24x |
| 2 | ENA/USD | 73.215 | 0.1271 | +1.12% | 2.18x |
| 3 | VVV/USD | 71.142 | 30.445 | +0.67% | 3.93x |
| 4 | RIVER/USD | 68.929 | 1.2445 | -0.21% | 0.96x |
| 5 | MON/USD | 56.758 | 0.00823 | -0.60% | 0.17x |
| 6 | TRX/USD | 41.166 | 0.284093 | +0.30% | 1.96x |
| 7 | KAS/USD | 39.584 | 0.02264 | +0.44% | 0.24x |
| 8 | LIGHTER/USD | 33.624 | 2.333 | -0.51% | 0.77x |
| 9 | XPL/USD | 32.876 | 0.0244 | +0.78% | 0.28x |
| 10 | XTEN/USD | 15.514 | 0.1676 | -0.06% | 3.20x |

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

- Persisted scans: 5179; predictions: 50023; observations: 3127831.
- Matured sampled outcomes across 1/6/24/48h: 147527; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1065 (sampled only; not a success-rate estimate).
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

**Writer:** 51399961415 · **Generation:** 5179 · **Legacy run:** 51399961415
**Main quote time:** 2026-12-23T17:59:56.722837+00:00 · **Legacy report time:** 2026-12-23T18:00:55.007952+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2646 | 99.28 | +1.69% | 3.24x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1271 | 90.63 | +1.12% | 2.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 30.445 | 89.47 | +0.67% | 3.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD | 1.2445 | 67.45 | -0.21% | 0.96x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | TRX/USD ⭐ | 0.284093 | 52.25 | +0.30% | 1.96x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 6 | MON/USD | 0.00823 | 45.42 | -0.60% | 0.17x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | KAS/USD | 0.02264 | 34.20 | +0.44% | 0.24x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 8 | XTEN/USD | 0.1676 | 30.22 | -0.06% | 3.20x | WEAK 30/100 | EXTREME 85/100 | Do nothing |
| 9 | XPL/USD | 0.0244 | 29.62 | +0.78% | 0.28x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 10 | LIGHTER/USD | 2.333 | 28.76 | -0.51% | 0.77x | WEAK 19/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2647 | 90.92 | +0.88% | 2.80x | 4590 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1274 | 90.42 | +1.03% | 10.40x | 5258 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 30.446 | 79.94 | +0.31% | 3.83x | 8996 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DRV/USD | 0.33784 | 60.19 | +0.09% | 1.61x | 951 | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 5 | TRX/USD ⭐ | 0.284023 | 48.51 | +0.33% | 2.13x | 4654 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | ONDO/USD | 0.15752 | 37.30 | +0.13% | 1.31x | 11079 | MODERATE 54/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLD/USD, ENA/USD, VVV/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
