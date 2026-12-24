# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T05:25:06.673619+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51516663939
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fc89d4985403d92fef55e4fc1ec97eae0fbce3d2 (atomic ledger/results publication)
**Ledger generation:** 5239 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 68.81 | 78.163 | 60.534 | +1.00% | +0.53% | 3.45x | 2.9 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03694 | 69.521 | 48.633 | +1.37% | +1.18% | 6.20x | 2.7 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1536.93 | 63.227 | 60.652 | +0.81% | +0.48% | 1.02x | 0.1 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TAO/USD | 170.419 | 62.341 | 60.062 | +0.98% | +0.24% | 1.11x | 3.6 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 716.92 | 62.137 | 57.035 | +0.73% | +0.75% | 1.14x | 6.1 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78261 | 60.497 | 62.093 | +1.08% | +0.33% | 0.68x | 0.9 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.91e-06 | 59.144 | 42.990 | +0.64% | +0.23% | 2.81x | 2.6 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0500001 | 57.992 | 57.969 | +0.53% | +0.29% | 0.86x | 1.4 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 47302.8 | 56.975 | 59.430 | +0.63% | +0.33% | 0.59x | 0.0 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.75396 | 56.612 | 40.041 | +0.56% | +0.31% | 7.42x | 5.6 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 11 | CC/USD | 0.08174 | 53.045 | 56.366 | +3.47% | +0.47% | 0.43x | 7.3 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XTEN/USD | 0.1756 | 41.380 | 50.483 | +4.46% | -0.06% | 0.12x | 22.9 | 2026-12-24T05:25:00.744413+00:00 | Not calibrated | WEAK 16/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 62.093 | 0.78261 | +0.33% | 0.68x |
| 2 | ETH/USD | 60.652 | 1536.93 | +0.48% | 1.02x |
| 3 | HYPE/USD | 60.534 | 68.81 | +0.53% | 3.45x |
| 4 | TAO/USD | 60.062 | 170.419 | +0.24% | 1.11x |
| 5 | XBT/USD | 59.430 | 47302.8 | +0.33% | 0.59x |
| 6 | XDG/USD | 57.969 | 0.0500001 | +0.29% | 0.86x |
| 7 | ZEC/USD | 57.035 | 716.92 | +0.75% | 1.14x |
| 8 | CC/USD | 56.366 | 0.08174 | +0.47% | 0.43x |
| 9 | XTEN/USD | 50.483 | 0.1756 | -0.06% | 0.12x |
| 10 | NIGHT/USD | 48.633 | 0.03694 | +1.18% | 6.20x |
| 11 | PEPE/USD | 42.990 | 3.91e-06 | +0.23% | 2.81x |
| 12 | LINK/USD | 40.041 | 7.75396 | +0.31% | 7.42x |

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

- Persisted scans: 5239; predictions: 50610; observations: 3163930.
- Matured sampled outcomes across 1/6/24/48h: 149433; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1089 (sampled only; not a success-rate estimate).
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

**Writer:** 51516663939 · **Generation:** 5239 · **Legacy run:** 51516663939
**Main quote time:** 2026-12-24T05:25:06.673619+00:00 · **Legacy report time:** 2026-12-24T05:25:55.140070+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 68.81 | 78.16 | +0.53% | 3.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03694 | 69.52 | +1.18% | 6.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1536.93 | 63.23 | +0.48% | 1.02x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD ⭐ | 170.419 | 62.34 | +0.24% | 1.11x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 716.92 | 62.14 | +0.75% | 1.14x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.78261 | 60.50 | +0.33% | 0.68x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 3.91e-06 | 59.14 | +0.23% | 2.81x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0500001 | 57.99 | +0.29% | 0.86x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 47302.8 | 56.97 | +0.33% | 0.59x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.75396 | 56.61 | +0.31% | 7.42x | STRONG 83/100 | HIGH 55/100 | Watch |
| 11 | CC/USD | 0.08174 | 53.05 | +0.47% | 0.43x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 12 | XTEN/USD | 0.1756 | 41.38 | -0.06% | 0.12x | WEAK 16/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 68.95 | 73.12 | +0.53% | 3.45x | 11560 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03695 | 66.15 | +1.18% | 6.20x | 13973 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1539.7 | 61.53 | +0.48% | 1.02x | 42422 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 59.43 | 59.98 | +0.39% | 2.17x | 29636 | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 723.31 | 59.31 | +0.75% | 1.14x | 36974 | STRONG 70/100 | HIGH 68/100 | Watch |
| 6 | TAO/USD ⭐ | 170.8371 | 59.16 | +0.24% | 1.11x | 9849 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, NIGHT/USD, ETH/USD, TAO/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
