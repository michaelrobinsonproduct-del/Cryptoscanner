# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T15:26:34.823427+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52989381648
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8a60e7a6c145663f8162de50fabe5943aea0d50 (atomic ledger/results publication)
**Ledger generation:** 6062 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0791 | 104.375 | 93.665 | +7.49% | +0.52% | 1.81x | 12.7 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 70.92 | 98.964 | 99.295 | +7.18% | +0.20% | 0.87x | 1.4 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 1036.15 | 97.552 | 97.538 | +6.45% | +0.96% | 0.52x | 4.9 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003654 | 82.426 | 81.158 | +4.94% | +0.16% | 1.04x | 8.2 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.09812 | 68.875 | 60.172 | +0.81% | -1.26% | 3.89x | 1.0 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1626.21 | 67.959 | 68.863 | +1.98% | -0.05% | 0.94x | 0.1 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 60.76 | 65.161 | 58.932 | +0.68% | -0.34% | 1.80x | 1.6 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.9754 | 63.861 | 70.732 | +6.51% | -0.13% | 0.38x | 14.3 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | LTC/USD | 40.97 | 59.631 | 66.677 | +2.02% | +0.17% | 0.21x | 4.9 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 50381.4 | 58.530 | 61.071 | +0.87% | -0.14% | 0.82x | 0.0 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0471692 | 54.217 | 56.752 | +0.29% | -0.02% | 0.76x | 0.3 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.003571 | 53.806 | 38.526 | +0.53% | +0.06% | 2.83x | 5.6 | 2026-12-31T15:26:28.859951+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.295 | 70.92 | +0.20% | 0.87x |
| 2 | ZEC/USD | 97.538 | 1036.15 | +0.96% | 0.52x |
| 3 | STRK/USD | 93.665 | 0.0791 | +0.52% | 1.81x |
| 4 | PUMP/USD | 81.158 | 0.003654 | +0.16% | 1.04x |
| 5 | ATOM/USD | 70.732 | 0.9754 | -0.13% | 0.38x |
| 6 | ETH/USD | 68.863 | 1626.21 | -0.05% | 0.94x |
| 7 | LTC/USD | 66.677 | 40.97 | +0.17% | 0.21x |
| 8 | XBT/USD | 61.071 | 50381.4 | -0.14% | 0.82x |
| 9 | CC/USD | 60.172 | 0.09812 | -1.26% | 3.89x |
| 10 | SOL/USD | 58.932 | 60.76 | -0.34% | 1.80x |
| 11 | XDG/USD | 56.752 | 0.0471692 | -0.02% | 0.76x |
| 12 | PENGU/USD | 38.526 | 0.003571 | +0.06% | 2.83x |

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

- Persisted scans: 6062; predictions: 58764; observations: 3661053.
- Matured sampled outcomes across 1/6/24/48h: 180983; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1271 (sampled only; not a success-rate estimate).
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

**Writer:** 52989381648 · **Generation:** 6062 · **Legacy run:** 52989381648
**Main quote time:** 2026-12-31T15:26:34.823427+00:00 · **Legacy report time:** 2026-12-31T15:27:24.980402+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0791 | 104.37 | +0.52% | 1.81x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 70.92 | 98.96 | +0.20% | 0.87x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 1036.15 | 97.55 | +0.96% | 0.52x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003654 | 82.43 | +0.16% | 1.04x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | CC/USD | 0.09812 | 68.88 | -1.26% | 3.89x | MODERATE 64/100 | HIGH 65/100 | Do nothing |
| 6 | ETH/USD | 1626.21 | 67.96 | -0.05% | 0.94x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 60.76 | 65.16 | -0.34% | 1.80x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 8 | ATOM/USD | 0.9754 | 63.86 | -0.13% | 0.38x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 9 | LTC/USD | 40.97 | 59.63 | +0.17% | 0.21x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 50381.4 | 58.53 | -0.14% | 0.82x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | XDG/USD | 0.0471692 | 54.22 | -0.02% | 0.76x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 12 | PENGU/USD | 0.003571 | 53.81 | +0.06% | 2.83x | STRONG 72/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07934 | 89.80 | +0.52% | 1.81x | 19943 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.00366 | 83.10 | +0.16% | 1.04x | 7509 | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | DASH/USD | 35.273 | 77.55 | +0.31% | 2.89x | 5379 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
