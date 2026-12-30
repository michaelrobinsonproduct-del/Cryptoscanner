# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T11:34:44.957952+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52740690170
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8a84ac829cc7ae6ce4da8ffd0ebb7ca4b20565e (atomic ledger/results publication)
**Ledger generation:** 5935 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4542 | 116.376 | 96.533 | +7.66% | +0.97% | 3.13x | 6.9 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DASH/USD | 32.1 | 101.635 | 84.289 | +9.92% | +0.47% | 6.71x | 12.5 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 949.24 | 94.715 | 97.736 | +9.76% | +0.44% | 0.48x | 4.5 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1585.72 | 94.057 | 76.876 | +3.22% | +0.44% | 2.69x | 1.4 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.0445 | 93.172 | 96.626 | +9.04% | +0.20% | 0.55x | 6.7 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003561 | 92.695 | 92.968 | +8.67% | -0.22% | 1.09x | 8.4 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 7 | UNI/USD | 4.6646 | 91.920 | 70.803 | +3.36% | +1.22% | 3.81x | 6.6 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | CC/USD | 0.09678 | 89.623 | 95.549 | +8.04% | -0.56% | 0.69x | 5.2 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1258 | 88.410 | 78.974 | +7.71% | +0.16% | 1.86x | 8.0 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.12212 | 84.221 | 94.672 | +7.46% | -0.30% | 0.11x | 10.7 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.28 | 78.807 | 59.637 | +0.77% | +0.83% | 9.22x | 1.5 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 48885.5 | 75.222 | 67.562 | +1.80% | +0.37% | 1.58x | 0.0 | 2026-12-30T11:34:37.245707+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.736 | 949.24 | +0.44% | 0.48x |
| 2 | NIGHT/USD | 96.626 | 0.0445 | +0.20% | 0.55x |
| 3 | NEAR/USD | 96.533 | 2.4542 | +0.97% | 3.13x |
| 4 | CC/USD | 95.549 | 0.09678 | -0.56% | 0.69x |
| 5 | ALGO/USD | 94.672 | 0.12212 | -0.30% | 0.11x |
| 6 | PENGU/USD | 92.968 | 0.003561 | -0.22% | 1.09x |
| 7 | DASH/USD | 84.289 | 32.1 | +0.47% | 6.71x |
| 8 | ENA/USD | 78.974 | 0.1258 | +0.16% | 1.86x |
| 9 | ETH/USD | 76.876 | 1585.72 | +0.44% | 2.69x |
| 10 | UNI/USD | 70.803 | 4.6646 | +1.22% | 3.81x |
| 11 | XBT/USD | 67.562 | 48885.5 | +0.37% | 1.58x |
| 12 | HYPE/USD | 59.637 | 65.28 | +0.83% | 9.22x |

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

- Persisted scans: 5935; predictions: 57250; observations: 3584220.
- Matured sampled outcomes across 1/6/24/48h: 174542; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52740690170 · **Generation:** 5935 · **Legacy run:** 52740690170
**Main quote time:** 2026-12-30T11:34:44.957952+00:00 · **Legacy report time:** 2026-12-30T11:35:29.603215+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4542 | 116.38 | +0.97% | 3.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD ⭐ | 32.1 | 101.64 | +0.47% | 6.71x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD | 949.24 | 94.72 | +0.44% | 0.48x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD ⭐ | 1585.72 | 94.06 | +0.44% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD | 0.0445 | 93.17 | +0.20% | 0.55x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 6 | PENGU/USD | 0.003561 | 92.70 | -0.22% | 1.09x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 7 | UNI/USD ⭐ | 4.6646 | 91.92 | +1.22% | 3.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | CC/USD | 0.09678 | 89.62 | -0.56% | 0.69x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 9 | ENA/USD | 0.1258 | 88.41 | +0.16% | 1.86x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | ALGO/USD | 0.12212 | 84.22 | -0.30% | 0.11x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 11 | HYPE/USD | 65.28 | 78.81 | +0.83% | 9.22x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD | 48885.5 | 75.22 | +0.37% | 1.58x | STRONG 83/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1585.67 | 92.56 | +0.50% | 1.70x | 39136 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4544 | 91.05 | +0.98% | 1.78x | 21659 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DASH/USD ⭐ | 32.129 | 89.42 | +1.11% | 2.69x | 4402 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | DOT/USD | 0.5451 | 89.21 | +0.74% | 1.62x | 8274 | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 5 | UNI/USD ⭐ | 4.6624 | 87.08 | +0.87% | 2.00x | 5045 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 60.61 | 77.03 | +0.46% | 1.11x | 29068 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, DASH/USD, ETH/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
