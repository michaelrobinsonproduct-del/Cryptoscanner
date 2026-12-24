# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T18:09:53.588878+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51640185024
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a3444407e3f3bfc7d2901867fd589525a4e63a6c (atomic ledger/results publication)
**Ledger generation:** 5298 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 780.17 | 106.588 | 95.640 | +9.62% | -0.81% | 8.33x | 8.7 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003058 | 93.862 | 89.444 | +9.53% | +0.13% | 1.38x | 6.5 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.131 | 92.060 | 78.961 | +3.97% | -0.38% | 33.98x | 7.6 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 49286.2 | 90.379 | 88.968 | +4.85% | -0.80% | 1.54x | 0.0 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XMR/USD | 391.02 | 89.604 | 77.155 | +3.38% | +0.70% | 1.89x | 3.1 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.81208 | 87.480 | 89.122 | +4.88% | -0.20% | 0.94x | 0.1 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.456 | 86.011 | 76.220 | +6.46% | -0.57% | 2.26x | 8.1 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ETH/USD | 1568.6 | 85.325 | 74.365 | +2.89% | -0.81% | 2.54x | 1.7 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.119766 | 81.483 | 73.809 | +3.95% | +0.20% | 1.67x | 2.4 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SOL/USD | 61 | 81.161 | 75.952 | +3.11% | -0.65% | 1.85x | 1.6 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.11293 | 80.272 | 72.654 | +3.76% | -0.09% | 1.81x | 8.9 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5835 | 75.683 | 66.846 | +1.81% | -0.58% | 2.17x | 1.7 | 2026-12-24T18:09:44.910874+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.640 | 780.17 | -0.81% | 8.33x |
| 2 | PUMP/USD | 89.444 | 0.003058 | +0.13% | 1.38x |
| 3 | XRP/USD | 89.122 | 0.81208 | -0.20% | 0.94x |
| 4 | XBT/USD | 88.968 | 49286.2 | -0.80% | 1.54x |
| 5 | ENA/USD | 78.961 | 0.131 | -0.38% | 33.98x |
| 6 | XMR/USD | 77.155 | 391.02 | +0.70% | 1.89x |
| 7 | LIGHTER/USD | 76.220 | 2.456 | -0.57% | 2.26x |
| 8 | SOL/USD | 75.952 | 61 | -0.65% | 1.85x |
| 9 | ETH/USD | 74.365 | 1568.6 | -0.81% | 2.54x |
| 10 | XLM/USD | 73.809 | 0.119766 | +0.20% | 1.67x |
| 11 | ALGO/USD | 72.654 | 0.11293 | -0.09% | 1.81x |
| 12 | SUI/USD | 66.846 | 0.5835 | -0.58% | 2.17x |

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

- Persisted scans: 5298; predictions: 51318; observations: 3199506.
- Matured sampled outcomes across 1/6/24/48h: 151967; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1122 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51640185024 · **Generation:** 5298 · **Legacy run:** 51640185024
**Main quote time:** 2026-12-24T18:09:53.588878+00:00 · **Legacy report time:** 2026-12-24T18:10:14.266258+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 780.17 | 106.59 | -0.81% | 8.33x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003058 | 93.86 | +0.13% | 1.38x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.131 | 92.06 | -0.38% | 33.98x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 49286.2 | 90.38 | -0.80% | 1.54x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | XMR/USD ⭐ | 391.02 | 89.60 | +0.70% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.81208 | 87.48 | -0.20% | 0.94x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 7 | LIGHTER/USD | 2.456 | 86.01 | -0.57% | 2.26x | STRONG 73/100 | HIGH 66/100 | Watch |
| 8 | ETH/USD ⭐ | 1568.6 | 85.32 | -0.81% | 2.54x | STRONG 83/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD ⭐ | 0.119766 | 81.48 | +0.20% | 1.67x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | SOL/USD ⭐ | 61 | 81.16 | -0.65% | 1.85x | STRONG 71/100 | HIGH 61/100 | Watch |
| 11 | ALGO/USD | 0.11293 | 80.27 | -0.09% | 1.81x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.5835 | 75.68 | -0.58% | 2.17x | MODERATE 68/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.8118 | 100.00 | +0.09% | 1.24x | 46272 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XLM/USD ⭐ | 0.119766 | 98.73 | +0.35% | 2.88x | 7864 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 391.28 | 92.27 | +0.70% | 3.84x | 12004 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1568.51 | 91.50 | +0.11% | 3.26x | 52559 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 60.97 | 89.98 | +0.13% | 2.04x | 32952 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD ⭐ | 0.003048 | 87.74 | +0.10% | 2.24x | 8298 | STRONG 99/100 | HIGH 55/100 | Watch |
| 7 | VVV/USD | 33.476 | 84.79 | +0.50% | 2.61x | 11039 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, XMR/USD, XRP/USD, ETH/USD, XLM/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
