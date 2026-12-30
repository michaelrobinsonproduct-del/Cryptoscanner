# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T22:35:59.732998+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52853295402
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da0cf8466a0cc6dea64e5db6200d934f4f33369c (atomic ledger/results publication)
**Ledger generation:** 5989 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003529 | 103.059 | 88.059 | +7.69% | +0.00% | 6.69x | 5.7 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09743 | 101.630 | 99.487 | +8.76% | +0.14% | 1.14x | 1.0 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 49573.9 | 92.270 | 77.596 | +3.23% | -0.07% | 4.59x | 0.0 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1276 | 91.320 | 77.880 | +9.25% | -0.31% | 4.28x | 15.7 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ETH/USD | 1584.89 | 89.241 | 76.686 | +3.17% | -0.20% | 2.35x | 1.0 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 4.9027 | 83.218 | 93.927 | +8.63% | -0.80% | 0.33x | 5.9 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XPL/USD | 0.02519 | 82.573 | 72.667 | +6.47% | -1.02% | 32.01x | 7.9 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04251 | 80.224 | 79.449 | +4.17% | -0.23% | 1.19x | 9.4 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.9 | 78.190 | 66.343 | +1.73% | -0.60% | 2.49x | 1.5 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.444 | 73.650 | 83.800 | +11.14% | -2.08% | 1.02x | 8.2 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | AAVE/USD | 94.91 | 69.874 | 71.926 | +4.78% | -0.73% | 1.16x | 10.5 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75318 | 64.812 | 58.258 | +0.47% | -0.28% | 1.79x | 0.1 | 2026-12-30T22:35:53.028144+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.487 | 0.09743 | +0.14% | 1.14x |
| 2 | UNI/USD | 93.927 | 4.9027 | -0.80% | 0.33x |
| 3 | PENGU/USD | 88.059 | 0.003529 | +0.00% | 6.69x |
| 4 | LIGHTER/USD | 83.800 | 2.444 | -2.08% | 1.02x |
| 5 | NIGHT/USD | 79.449 | 0.04251 | -0.23% | 1.19x |
| 6 | ENA/USD | 77.880 | 0.1276 | -0.31% | 4.28x |
| 7 | XBT/USD | 77.596 | 49573.9 | -0.07% | 4.59x |
| 8 | ETH/USD | 76.686 | 1584.89 | -0.20% | 2.35x |
| 9 | XPL/USD | 72.667 | 0.02519 | -1.02% | 32.01x |
| 10 | AAVE/USD | 71.926 | 94.91 | -0.73% | 1.16x |
| 11 | HYPE/USD | 66.343 | 65.9 | -0.60% | 2.49x |
| 12 | XRP/USD | 58.258 | 0.75318 | -0.28% | 1.79x |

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

- Persisted scans: 5989; predictions: 57894; observations: 3616868.
- Matured sampled outcomes across 1/6/24/48h: 177018; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52853295402 · **Generation:** 5989 · **Legacy run:** 52853295402
**Main quote time:** 2026-12-30T22:35:59.732998+00:00 · **Legacy report time:** 2026-12-30T22:36:52.983920+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD | 0.003529 | 103.06 | +0.00% | 6.69x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.09743 | 101.63 | +0.14% | 1.14x | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 49573.9 | 92.27 | -0.07% | 4.59x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.1276 | 91.32 | -0.31% | 4.28x | STRONG 71/100 | HIGH 67/100 | Watch |
| 5 | ETH/USD | 1584.89 | 89.24 | -0.20% | 2.35x | STRONG 75/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD | 4.9027 | 83.22 | -0.80% | 0.33x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | XPL/USD | 0.02519 | 82.57 | -1.02% | 32.01x | STRONG 71/100 | VERY_HIGH 77/100 | Watch |
| 8 | NIGHT/USD | 0.04251 | 80.22 | -0.23% | 1.19x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 9 | HYPE/USD | 65.9 | 78.19 | -0.60% | 2.49x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 10 | LIGHTER/USD | 2.444 | 73.65 | -2.08% | 1.02x | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | AAVE/USD | 94.91 | 69.87 | -0.73% | 1.16x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 12 | XRP/USD | 0.75318 | 64.81 | -0.28% | 1.79x | MODERATE 52/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5659 | 100.00 | +0.29% | 3.47x | 31383 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09742 | 88.67 | +0.14% | 1.14x | 16710 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
