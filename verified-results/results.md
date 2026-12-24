# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T13:29:16.205181+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51593353802
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 769f0bff2da5481c430a7f13d6e80cb5bca92752 (atomic ledger/results publication)
**Ledger generation:** 5276 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 759.57 | 119.346 | 98.222 | +6.72% | +1.22% | 2.68x | 3.6 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1327 | 98.524 | 84.652 | +5.32% | -0.23% | 4.69x | 7.5 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 34.339 | 90.272 | 91.941 | +5.98% | +0.85% | 0.41x | 9.9 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79089 | 85.115 | 69.963 | +2.15% | +0.03% | 3.29x | 0.1 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 60.5 | 84.533 | 70.029 | +2.27% | -0.10% | 2.66x | 1.7 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.05969 | 84.177 | 74.398 | +8.45% | -1.04% | 5.34x | 21.8 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 7 | ETH/USD | 1568.33 | 82.995 | 74.687 | +2.87% | -0.16% | 1.91x | 0.8 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002987 | 82.610 | 84.132 | +6.98% | +0.30% | 0.70x | 10.0 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 48601.5 | 80.153 | 78.771 | +3.40% | -0.20% | 1.24x | 0.0 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0502884 | 78.029 | 62.517 | +1.11% | +0.10% | 10.71x | 0.5 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.58 | 73.279 | 58.452 | +1.20% | -0.03% | 11.45x | 1.7 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 12 | INJ/USD | 5.278 | 67.054 | 70.744 | +5.64% | +0.09% | 0.58x | 7.6 | 2026-12-24T13:29:08.227784+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.222 | 759.57 | +1.22% | 2.68x |
| 2 | VVV/USD | 91.941 | 34.339 | +0.85% | 0.41x |
| 3 | ENA/USD | 84.652 | 0.1327 | -0.23% | 4.69x |
| 4 | PUMP/USD | 84.132 | 0.002987 | +0.30% | 0.70x |
| 5 | XBT/USD | 78.771 | 48601.5 | -0.20% | 1.24x |
| 6 | ETH/USD | 74.687 | 1568.33 | -0.16% | 1.91x |
| 7 | STRK/USD | 74.398 | 0.05969 | -1.04% | 5.34x |
| 8 | INJ/USD | 70.744 | 5.278 | +0.09% | 0.58x |
| 9 | SOL/USD | 70.029 | 60.5 | -0.10% | 2.66x |
| 10 | XRP/USD | 69.963 | 0.79089 | +0.03% | 3.29x |
| 11 | XDG/USD | 62.517 | 0.0502884 | +0.10% | 10.71x |
| 12 | SUI/USD | 58.452 | 0.58 | -0.03% | 11.45x |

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

- Persisted scans: 5276; predictions: 51054; observations: 3186241.
- Matured sampled outcomes across 1/6/24/48h: 151003; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1113 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51593353802 · **Generation:** 5276 · **Legacy run:** 51593353802
**Main quote time:** 2026-12-24T13:29:16.205181+00:00 · **Legacy report time:** 2026-12-24T13:30:16.412233+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 759.57 | 119.35 | +1.22% | 2.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1327 | 98.52 | -0.23% | 4.69x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 34.339 | 90.27 | +0.85% | 0.41x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79089 | 85.11 | +0.03% | 3.29x | STRONG 98/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 60.5 | 84.53 | -0.10% | 2.66x | STRONG 82/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.05969 | 84.18 | -1.04% | 5.34x | MODERATE 62/100 | VERY_HIGH 77/100 | Watch |
| 7 | ETH/USD ⭐ | 1568.33 | 82.99 | -0.16% | 1.91x | STRONG 71/100 | HIGH 61/100 | Watch |
| 8 | PUMP/USD | 0.002987 | 82.61 | +0.30% | 0.70x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 48601.5 | 80.15 | -0.20% | 1.24x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0502884 | 78.03 | +0.10% | 10.71x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.58 | 73.28 | -0.03% | 11.45x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 12 | INJ/USD | 5.278 | 67.05 | +0.09% | 0.58x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 758.3 | 96.54 | +1.28% | 2.61x | 39541 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1567.73 | 88.69 | +0.07% | 1.65x | 46328 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.79096 | 84.79 | +0.23% | 5.31x | 22266 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.53 | 82.84 | +0.17% | 2.46x | 30283 | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | HBAR/USD | 0.0472 | 82.27 | +0.11% | 4.63x | 3728 | STRONG 86/100 | HIGH 60/100 | Watch |
| 6 | CC/USD | 0.08242 | 81.83 | +0.29% | 2.90x | 5766 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, XRP/USD, SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
