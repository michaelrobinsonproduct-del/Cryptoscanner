# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T10:24:53.378648+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52729525381
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3b62b0caa5bd7135a7cadccfda900e9462e1bed7 (atomic ledger/results publication)
**Ledger generation:** 5928 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 939.35 | 102.888 | 98.296 | +8.62% | +0.23% | 1.34x | 3.4 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003564 | 93.427 | 94.201 | +8.76% | -0.06% | 0.95x | 5.6 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CC/USD | 0.09737 | 91.542 | 97.053 | +8.70% | -0.19% | 0.55x | 5.1 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04411 | 91.263 | 98.867 | +8.09% | -0.96% | 0.72x | 2.3 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.12028 | 86.823 | 91.325 | +5.84% | -0.05% | 0.57x | 9.2 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VVV/USD | 36.771 | 85.819 | 71.627 | +3.13% | -0.16% | 4.18x | 10.6 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DASH/USD | 31.575 | 80.109 | 85.588 | +8.12% | -0.42% | 0.66x | 7.9 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3613 | 77.764 | 77.790 | +3.59% | -0.24% | 1.12x | 4.7 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1244 | 76.088 | 78.519 | +6.51% | +0.00% | 0.76x | 8.0 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1574.07 | 64.757 | 71.848 | +2.47% | +0.04% | 0.27x | 0.8 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 60.25 | 63.163 | 65.384 | +1.60% | +0.02% | 0.77x | 1.7 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 12 | UNI/USD | 4.6425 | 59.870 | 67.217 | +2.87% | -0.00% | 0.27x | 6.5 | 2026-12-30T10:24:45.426049+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.867 | 0.04411 | -0.96% | 0.72x |
| 2 | ZEC/USD | 98.296 | 939.35 | +0.23% | 1.34x |
| 3 | CC/USD | 97.053 | 0.09737 | -0.19% | 0.55x |
| 4 | PENGU/USD | 94.201 | 0.003564 | -0.06% | 0.95x |
| 5 | ALGO/USD | 91.325 | 0.12028 | -0.05% | 0.57x |
| 6 | DASH/USD | 85.588 | 31.575 | -0.42% | 0.66x |
| 7 | ENA/USD | 78.519 | 0.1244 | +0.00% | 0.76x |
| 8 | NEAR/USD | 77.790 | 2.3613 | -0.24% | 1.12x |
| 9 | ETH/USD | 71.848 | 1574.07 | +0.04% | 0.27x |
| 10 | VVV/USD | 71.627 | 36.771 | -0.16% | 4.18x |
| 11 | UNI/USD | 67.217 | 4.6425 | -0.00% | 0.27x |
| 12 | SOL/USD | 65.384 | 60.25 | +0.02% | 0.77x |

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

- Persisted scans: 5928; predictions: 57166; observations: 3579991.
- Matured sampled outcomes across 1/6/24/48h: 174274; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52729525381 · **Generation:** 5928 · **Legacy run:** 52729525381
**Main quote time:** 2026-12-30T10:24:53.378648+00:00 · **Legacy report time:** 2026-12-30T10:25:29.107337+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 939.35 | 102.89 | +0.23% | 1.34x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD | 0.003564 | 93.43 | -0.06% | 0.95x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | CC/USD | 0.09737 | 91.54 | -0.19% | 0.55x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD | 0.04411 | 91.26 | -0.96% | 0.72x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | ALGO/USD | 0.12028 | 86.82 | -0.05% | 0.57x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | VVV/USD ⭐ | 36.771 | 85.82 | -0.16% | 4.18x | STRONG 78/100 | HIGH 67/100 | Watch |
| 7 | DASH/USD | 31.575 | 80.11 | -0.42% | 0.66x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | NEAR/USD | 2.3613 | 77.76 | -0.24% | 1.12x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 9 | ENA/USD | 0.1244 | 76.09 | +0.00% | 0.76x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1574.07 | 64.76 | +0.04% | 0.27x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 60.25 | 63.16 | +0.02% | 0.77x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 12 | UNI/USD | 4.6425 | 59.87 | -0.00% | 0.27x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06584 | 96.17 | +1.55% | 3.96x | 13771 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 36.802 | 85.41 | +0.59% | 4.91x | 12957 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
