# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T20:21:23.242822+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49637041906
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d7b4f1eb8439410b44af632c2ab93dd51c14286 (atomic ledger/results publication)
**Ledger generation:** 4290 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1011 | 91.575 | 94.553 | +11.10% | +0.43% | 0.48x | 10.9 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 23.074 | 83.804 | 87.545 | +7.22% | -0.41% | 0.83x | 13.9 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | LTC/USD | 40.73 | 83.257 | 72.340 | +2.83% | +0.67% | 1.76x | 4.9 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 64.08 | 78.101 | 89.748 | +5.19% | -0.82% | 0.25x | 3.1 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.05847 | 72.701 | 75.330 | +7.26% | -0.32% | 0.90x | 17.1 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ETH/USD | 1408.74 | 70.881 | 67.704 | +1.82% | -0.11% | 1.37x | 0.1 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STRK/USD | 0.0444 | 70.454 | 71.154 | +4.89% | -0.34% | 1.10x | 15.8 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | CRV/USD | 0.12409 | 69.628 | 77.581 | +6.43% | -0.15% | 0.28x | 8.1 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.3789 | 68.700 | 77.667 | +3.63% | -0.42% | 0.31x | 5.5 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LINK/USD | 7.1277 | 65.224 | 75.809 | +3.45% | -0.38% | 0.13x | 6.7 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75456 | 60.489 | 63.290 | +1.23% | -0.02% | 0.73x | 0.7 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 56.17 | 53.972 | 58.120 | +0.57% | -0.14% | 0.66x | 1.8 | 2026-12-15T20:21:14.555816+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.553 | 0.1011 | +0.43% | 0.48x |
| 2 | HYPE/USD | 89.748 | 64.08 | -0.82% | 0.25x |
| 3 | VVV/USD | 87.545 | 23.074 | -0.41% | 0.83x |
| 4 | NEAR/USD | 77.667 | 2.3789 | -0.42% | 0.31x |
| 5 | CRV/USD | 77.581 | 0.12409 | -0.15% | 0.28x |
| 6 | LINK/USD | 75.809 | 7.1277 | -0.38% | 0.13x |
| 7 | FARTCOIN/USD | 75.330 | 0.05847 | -0.32% | 0.90x |
| 8 | LTC/USD | 72.340 | 40.73 | +0.67% | 1.76x |
| 9 | STRK/USD | 71.154 | 0.0444 | -0.34% | 1.10x |
| 10 | ETH/USD | 67.704 | 1408.74 | -0.11% | 1.37x |
| 11 | XRP/USD | 63.290 | 0.75456 | -0.02% | 0.73x |
| 12 | SOL/USD | 58.120 | 56.17 | -0.14% | 0.66x |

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

- Persisted scans: 4290; predictions: 41392; observations: 2594281.
- Matured sampled outcomes across 1/6/24/48h: 122429; gap abstentions: 38317. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49637041906 · **Generation:** 4290 · **Legacy run:** 49637041906
**Main quote time:** 2026-12-15T20:21:23.242822+00:00 · **Legacy report time:** 2026-12-15T20:21:48.338485+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1011 | 91.58 | +0.43% | 0.48x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 23.074 | 83.80 | -0.41% | 0.83x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 3 | LTC/USD ⭐ | 40.73 | 83.26 | +0.67% | 1.76x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 64.08 | 78.10 | -0.82% | 0.25x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | FARTCOIN/USD | 0.05847 | 72.70 | -0.32% | 0.90x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 6 | ETH/USD | 1408.74 | 70.88 | -0.11% | 1.37x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | STRK/USD | 0.0444 | 70.45 | -0.34% | 1.10x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | CRV/USD | 0.12409 | 69.63 | -0.15% | 0.28x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 9 | NEAR/USD | 2.3789 | 68.70 | -0.42% | 0.31x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | LINK/USD | 7.1277 | 65.22 | -0.38% | 0.13x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.75456 | 60.49 | -0.02% | 0.73x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 56.17 | 53.97 | -0.14% | 0.66x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.81 | 83.59 | +0.67% | 1.76x | 19298 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
