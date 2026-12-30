# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T08:34:44.537245+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52712112573
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0bdd64640f62402f14ada31a99e23e554c19f3e4 (atomic ledger/results publication)
**Ledger generation:** 5918 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09908 | 103.724 | 99.495 | +10.61% | +0.74% | 1.05x | 1.0 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 948.1 | 96.550 | 98.048 | +9.63% | -0.03% | 0.86x | 3.9 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06453 | 90.880 | 88.734 | +9.97% | +0.24% | 1.09x | 12.4 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003654 | 90.699 | 92.403 | +11.50% | +0.66% | 0.50x | 8.2 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04461 | 87.703 | 94.296 | +9.31% | +0.00% | 0.34x | 4.5 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3777 | 87.055 | 81.367 | +4.31% | +0.94% | 1.10x | 7.6 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75616 | 77.134 | 61.041 | +0.87% | +0.22% | 3.31x | 0.1 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1572.69 | 75.422 | 71.600 | +2.38% | +0.08% | 1.34x | 0.1 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1226 | 73.325 | 67.341 | +4.97% | +0.57% | 1.31x | 8.2 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 10 | SOL/USD | 60.27 | 72.316 | 65.621 | +1.64% | +0.30% | 1.52x | 1.7 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | SUI/USD | 0.5573 | 69.418 | 57.367 | +1.62% | +0.22% | 2.10x | 1.8 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 48597.1 | 62.403 | 63.358 | +1.20% | +0.23% | 0.79x | 0.0 | 2026-12-30T08:34:38.655226+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.495 | 0.09908 | +0.74% | 1.05x |
| 2 | ZEC/USD | 98.048 | 948.1 | -0.03% | 0.86x |
| 3 | NIGHT/USD | 94.296 | 0.04461 | +0.00% | 0.34x |
| 4 | PENGU/USD | 92.403 | 0.003654 | +0.66% | 0.50x |
| 5 | STRK/USD | 88.734 | 0.06453 | +0.24% | 1.09x |
| 6 | NEAR/USD | 81.367 | 2.3777 | +0.94% | 1.10x |
| 7 | ETH/USD | 71.600 | 1572.69 | +0.08% | 1.34x |
| 8 | ENA/USD | 67.341 | 0.1226 | +0.57% | 1.31x |
| 9 | SOL/USD | 65.621 | 60.27 | +0.30% | 1.52x |
| 10 | XBT/USD | 63.358 | 48597.1 | +0.23% | 0.79x |
| 11 | XRP/USD | 61.041 | 0.75616 | +0.22% | 3.31x |
| 12 | SUI/USD | 57.367 | 0.5573 | +0.22% | 2.10x |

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

- Persisted scans: 5918; predictions: 57046; observations: 3573950.
- Matured sampled outcomes across 1/6/24/48h: 173870; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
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

**Writer:** 52712112573 · **Generation:** 5918 · **Legacy run:** 52712112573
**Main quote time:** 2026-12-30T08:34:44.537245+00:00 · **Legacy report time:** 2026-12-30T08:35:30.529165+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09908 | 103.72 | +0.74% | 1.05x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 948.1 | 96.55 | -0.03% | 0.86x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD | 0.06453 | 90.88 | +0.24% | 1.09x | STRONG 75/100 | HIGH 68/100 | Watch |
| 4 | PENGU/USD | 0.003654 | 90.70 | +0.66% | 0.50x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD | 0.04461 | 87.70 | +0.00% | 0.34x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 2.3777 | 87.05 | +0.94% | 1.10x | STRONG 79/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD | 0.75616 | 77.13 | +0.22% | 3.31x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD | 1572.69 | 75.42 | +0.08% | 1.34x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | ENA/USD ⭐ | 0.1226 | 73.33 | +0.57% | 1.31x | STRONG 92/100 | HIGH 60/100 | Watch |
| 10 | SOL/USD | 60.27 | 72.32 | +0.30% | 1.52x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 11 | SUI/USD | 0.5573 | 69.42 | +0.22% | 2.10x | STRONG 90/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 48597.1 | 62.40 | +0.23% | 0.79x | MODERATE 61/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09906 | 91.16 | +0.29% | 1.60x | 18199 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1226 | 82.51 | +0.16% | 3.08x | 3300 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
