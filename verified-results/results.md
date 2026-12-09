# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T18:14:23.496714+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48370399138
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28bdc61e8749f5387b81d7ea9785c57bb5eaec39 (atomic ledger/results publication)
**Ledger generation:** 3573 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.63 | 98.749 | 98.428 | +7.27% | +0.19% | 0.94x | 3.1 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 50847.4 | 95.575 | 99.990 | +7.51% | +0.14% | 0.49x | 0.0 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.0772 | 91.234 | 80.405 | +9.74% | +2.42% | 0.87x | 22.1 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ETH/USD | 1510.98 | 89.948 | 94.950 | +5.78% | +0.47% | 0.27x | 1.1 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81456 | 77.239 | 78.064 | +3.30% | +0.70% | 0.57x | 0.1 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 62.17 | 76.641 | 83.401 | +4.17% | +0.50% | 0.07x | 1.6 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 35.95 | 74.129 | 71.124 | +2.89% | +0.50% | 1.05x | 5.6 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 8 | VVV/USD | 24.07 | 68.265 | 73.402 | +4.67% | +0.56% | 0.20x | 8.7 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.47 | 68.096 | 74.648 | +2.81% | +0.21% | 0.24x | 0.0 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.130749 | 67.474 | 71.797 | +2.53% | +0.51% | 0.31x | 1.8 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0493356 | 66.126 | 66.447 | +1.67% | +0.38% | 0.78x | 0.5 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 12 | AAVE/USD | 91.35 | 61.670 | 68.475 | +3.21% | +0.33% | 0.15x | 4.4 | 2026-12-09T18:14:17.136804+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50847.4 | +0.14% | 0.49x |
| 2 | HYPE/USD | 98.428 | 63.63 | +0.19% | 0.94x |
| 3 | ETH/USD | 94.950 | 1510.98 | +0.47% | 0.27x |
| 4 | SOL/USD | 83.401 | 62.17 | +0.50% | 0.07x |
| 5 | TRUST/USD | 80.405 | 0.0772 | +2.42% | 0.87x |
| 6 | XRP/USD | 78.064 | 0.81456 | +0.70% | 0.57x |
| 7 | LINK/USD | 74.648 | 7.47 | +0.21% | 0.24x |
| 8 | VVV/USD | 73.402 | 24.07 | +0.56% | 0.20x |
| 9 | ADA/USD | 71.797 | 0.130749 | +0.51% | 0.31x |
| 10 | LTC/USD | 71.124 | 35.95 | +0.50% | 1.05x |
| 11 | AAVE/USD | 68.475 | 91.35 | +0.33% | 0.15x |
| 12 | XDG/USD | 66.447 | 0.0493356 | +0.38% | 0.78x |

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

- Persisted scans: 3573; predictions: 33604; observations: 2165220.
- Matured sampled outcomes across 1/6/24/48h: 94291; gap abstentions: 36409. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48370399138 · **Generation:** 3573 · **Legacy run:** 48370399138
**Main quote time:** 2026-12-09T18:14:23.496714+00:00 · **Legacy report time:** 2026-12-09T18:14:59.711231+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.63 | 98.75 | +0.19% | 0.94x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 50847.4 | 95.58 | +0.14% | 0.49x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | TRUST/USD | 0.0772 | 91.23 | +2.42% | 0.87x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1510.98 | 89.95 | +0.47% | 0.27x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.81456 | 77.24 | +0.70% | 0.57x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 62.17 | 76.64 | +0.50% | 0.07x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD ⭐ | 35.95 | 74.13 | +0.50% | 1.05x | STRONG 82/100 | HIGH 62/100 | Watch |
| 8 | VVV/USD | 24.07 | 68.26 | +0.56% | 0.20x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.47 | 68.10 | +0.21% | 0.24x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.130749 | 67.47 | +0.51% | 0.31x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0493356 | 66.13 | +0.38% | 0.78x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 12 | AAVE/USD | 91.35 | 61.67 | +0.33% | 0.15x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.07057 | 79.34 | +0.23% | 2.18x | 4358 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 35.97 | 77.17 | +0.50% | 1.05x | 13119 | STRONG 84/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
