# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T07:55:30.340954+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51750271449
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 15d0a9fc24d3fe9fc1fc017156dcbd21db400a8d (atomic ledger/results publication)
**Ledger generation:** 5357 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03911 | 88.349 | 92.484 | +7.71% | +0.75% | 0.21x | 2.6 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 50002.9 | 85.599 | 64.889 | +1.67% | +1.14% | 5.88x | 3.6 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.2774 | 82.697 | 62.782 | +1.46% | +0.98% | 3.26x | 4.8 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1580.34 | 81.973 | 62.801 | +1.28% | +0.83% | 3.18x | 2.3 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 61.88 | 80.417 | 62.085 | +1.13% | +0.67% | 9.33x | 1.6 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.96114 | 72.479 | 54.935 | +0.49% | +0.51% | 3.74x | 5.4 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ZEC/USD | 815.86 | 71.938 | 59.270 | +0.95% | +0.82% | 1.86x | 4.8 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XRP/USD | 0.81893 | 69.967 | 62.272 | +1.05% | +0.64% | 1.45x | 0.1 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5694 | 66.547 | 46.222 | +1.86% | +1.06% | 4.60x | 3.5 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XMR/USD | 391.85 | 65.818 | 65.565 | +2.00% | +0.88% | 0.59x | 6.9 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CC/USD | 0.08393 | 63.955 | 47.700 | +1.73% | +0.25% | 5.84x | 1.2 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5927 | 61.273 | 65.436 | +1.61% | +0.87% | 0.15x | 1.7 | 2026-12-25T07:55:24.224020+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.484 | 0.03911 | +0.75% | 0.21x |
| 2 | XMR/USD | 65.565 | 391.85 | +0.88% | 0.59x |
| 3 | SUI/USD | 65.436 | 0.5927 | +0.87% | 0.15x |
| 4 | XBT/USD | 64.889 | 50002.9 | +1.14% | 5.88x |
| 5 | ETH/USD | 62.801 | 1580.34 | +0.83% | 3.18x |
| 6 | NEAR/USD | 62.782 | 2.2774 | +0.98% | 3.26x |
| 7 | XRP/USD | 62.272 | 0.81893 | +0.64% | 1.45x |
| 8 | SOL/USD | 62.085 | 61.88 | +0.67% | 9.33x |
| 9 | ZEC/USD | 59.270 | 815.86 | +0.82% | 1.86x |
| 10 | LINK/USD | 54.935 | 7.96114 | +0.51% | 3.74x |
| 11 | CC/USD | 47.700 | 0.08393 | +0.25% | 5.84x |
| 12 | DOT/USD | 46.222 | 0.5694 | +1.06% | 4.60x |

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

- Persisted scans: 5357; predictions: 51982; observations: 3235081.
- Matured sampled outcomes across 1/6/24/48h: 154595; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51750271449 · **Generation:** 5357 · **Legacy run:** 51750271449
**Main quote time:** 2026-12-25T07:55:30.340954+00:00 · **Legacy report time:** 2026-12-25T07:55:51.986586+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03911 | 88.35 | +0.75% | 0.21x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD ⭐ | 50002.9 | 85.60 | +1.14% | 5.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.2774 | 82.70 | +0.98% | 3.26x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1580.34 | 81.97 | +0.83% | 3.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 61.88 | 80.42 | +0.67% | 9.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 7.96114 | 72.48 | +0.51% | 3.74x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | ZEC/USD ⭐ | 815.86 | 71.94 | +0.82% | 1.86x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD ⭐ | 0.81893 | 69.97 | +0.64% | 1.45x | STRONG 90/100 | HIGH 55/100 | Watch |
| 9 | DOT/USD | 0.5694 | 66.55 | +1.06% | 4.60x | STRONG 88/100 | HIGH 60/100 | Watch |
| 10 | XMR/USD | 391.85 | 65.82 | +0.88% | 0.59x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | CC/USD ⭐ | 0.08393 | 63.95 | +0.25% | 5.84x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 12 | SUI/USD | 0.5927 | 61.27 | +0.87% | 0.15x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49978.3 | 82.79 | +1.14% | 5.88x | 172472 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.68367 | 76.99 | +0.21% | 1.06x | 43374 | MODERATE 68/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD ⭐ | 1579.6 | 76.25 | +0.83% | 3.18x | 54009 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD | 0.7987 | 74.95 | +1.61% | 2.93x | 1622 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 5 | SOL/USD ⭐ | 61.85 | 71.71 | +0.67% | 9.33x | 33633 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | CC/USD ⭐ | 0.08393 | 67.87 | +0.25% | 5.84x | 7005 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.81849 | 67.39 | +0.64% | 1.45x | 51192 | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0505512 | 67.04 | +0.90% | 1.96x | 19135 | STRONG 79/100 | HIGH 55/100 | Watch |
| 9 | ZEC/USD ⭐ | 815 | 64.10 | +0.82% | 1.86x | 54114 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, ETH/USD, SOL/USD, ZEC/USD, XRP/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
