# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T17:09:39.439493+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49597615280
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8401bfabff3109791ce10e00b40728bb9db0063 (atomic ledger/results publication)
**Ledger generation:** 4271 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09819 | 90.025 | 94.909 | +7.90% | +0.28% | 0.37x | 10.2 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.594 | 75.607 | 73.824 | +9.61% | +0.10% | 1.13x | 15.1 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | QNT/USD | 113.99 | 74.683 | 60.383 | +2.52% | -0.14% | 4.24x | 9.7 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.120364 | 68.660 | 59.638 | +2.26% | -0.02% | 1.91x | 5.7 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRAC/USD | 0.2231 | 63.239 | 59.067 | +10.34% | -0.13% | 1.48x | 36.0 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.51 | 62.670 | 60.967 | +0.97% | -0.08% | 1.21x | 1.6 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CC/USD | 0.07289 | 62.600 | 66.261 | +4.20% | -0.47% | 0.87x | 4.1 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 6.93782 | 55.739 | 57.211 | +0.70% | +0.05% | 0.83x | 5.3 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8217 | 50.179 | 45.263 | +0.76% | +0.16% | 1.41x | 5.0 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 10 | VVV/USD | 22.114 | 49.904 | 62.958 | +2.76% | -0.96% | 0.17x | 9.0 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | INJ/USD | 4.711 | 46.036 | 51.189 | +1.90% | -0.19% | 0.58x | 6.4 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3687.6 | 44.446 | 43.053 | +1.11% | +0.23% | 1.03x | 0.3 | 2026-12-15T17:09:29.491078+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.909 | 0.09819 | +0.28% | 0.37x |
| 2 | PEARL/USD | 73.824 | 1.594 | +0.10% | 1.13x |
| 3 | CC/USD | 66.261 | 0.07289 | -0.47% | 0.87x |
| 4 | VVV/USD | 62.958 | 22.114 | -0.96% | 0.17x |
| 5 | HYPE/USD | 60.967 | 61.51 | -0.08% | 1.21x |
| 6 | QNT/USD | 60.383 | 113.99 | -0.14% | 4.24x |
| 7 | ADA/USD | 59.638 | 0.120364 | -0.02% | 1.91x |
| 8 | TRAC/USD | 59.067 | 0.2231 | -0.13% | 1.48x |
| 9 | LINK/USD | 57.211 | 6.93782 | +0.05% | 0.83x |
| 10 | INJ/USD | 51.189 | 4.711 | -0.19% | 0.58x |
| 11 | UNI/USD | 45.263 | 3.8217 | +0.16% | 1.41x |
| 12 | XAUT/USD | 43.053 | 3687.6 | +0.23% | 1.03x |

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

- Persisted scans: 4271; predictions: 41164; observations: 2582995.
- Matured sampled outcomes across 1/6/24/48h: 121985; gap abstentions: 37943. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49597615280 · **Generation:** 4271 · **Legacy run:** 49597615280
**Main quote time:** 2026-12-15T17:09:39.439493+00:00 · **Legacy report time:** 2026-12-15T17:10:05.482783+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09819 | 90.02 | +0.28% | 0.37x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.594 | 75.61 | +0.10% | 1.13x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 3 | QNT/USD | 113.99 | 74.68 | -0.14% | 4.24x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD | 0.120364 | 68.66 | -0.02% | 1.91x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | TRAC/USD | 0.2231 | 63.24 | -0.13% | 1.48x | WEAK 37/100 | VERY_HIGH 78/100 | Watch |
| 6 | HYPE/USD | 61.51 | 62.67 | -0.08% | 1.21x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | CC/USD | 0.07289 | 62.60 | -0.47% | 0.87x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 6.93782 | 55.74 | +0.05% | 0.83x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD | 3.8217 | 50.18 | +0.16% | 1.41x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 10 | VVV/USD | 22.114 | 49.90 | -0.96% | 0.17x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | INJ/USD | 4.711 | 46.04 | -0.19% | 0.58x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3687.6 | 44.45 | +0.23% | 1.03x | MODERATE 57/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD | 0.001388 | 81.69 | +0.87% | 6.91x | 4025 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.594 | 75.80 | +0.14% | 1.39x | 7529 | STRONG 78/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
