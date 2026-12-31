# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T13:56:30.048690+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52976161306
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e33ce0d593db28f653dba5ecd1cd1109442cc196 (atomic ledger/results publication)
**Ledger generation:** 6056 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003748 | 111.491 | 95.017 | +7.64% | +0.29% | 4.48x | 2.7 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1062.4 | 108.914 | 98.211 | +9.15% | +0.17% | 1.99x | 3.6 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.08232 | 108.824 | 96.966 | +11.86% | +0.34% | 2.02x | 6.1 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | DASH/USD | 36.155 | 91.563 | 86.320 | +5.67% | -0.62% | 1.83x | 7.2 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.96 | 90.454 | 98.590 | +7.24% | +0.13% | 0.12x | 2.8 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 41.6 | 89.475 | 78.898 | +3.59% | +0.12% | 2.00x | 2.4 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.130355 | 81.728 | 73.924 | +3.04% | +0.08% | 1.74x | 2.7 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CC/USD | 0.10175 | 79.187 | 82.370 | +4.54% | -1.42% | 1.39x | 8.8 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | MODERATE 60/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1638.36 | 78.400 | 74.197 | +2.75% | +0.18% | 1.33x | 0.1 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 62.55 | 78.066 | 79.718 | +3.65% | +0.03% | 0.82x | 1.6 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0479084 | 75.704 | 67.030 | +1.87% | -0.14% | 1.94x | 1.3 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.6503 | 73.989 | 79.394 | +3.97% | -0.13% | 0.52x | 6.8 | 2026-12-31T13:56:24.044852+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.590 | 70.96 | +0.13% | 0.12x |
| 2 | ZEC/USD | 98.211 | 1062.4 | +0.17% | 1.99x |
| 3 | STRK/USD | 96.966 | 0.08232 | +0.34% | 2.02x |
| 4 | PUMP/USD | 95.017 | 0.003748 | +0.29% | 4.48x |
| 5 | DASH/USD | 86.320 | 36.155 | -0.62% | 1.83x |
| 6 | CC/USD | 82.370 | 0.10175 | -1.42% | 1.39x |
| 7 | SOL/USD | 79.718 | 62.55 | +0.03% | 0.82x |
| 8 | NEAR/USD | 79.394 | 2.6503 | -0.13% | 0.52x |
| 9 | LTC/USD | 78.898 | 41.6 | +0.12% | 2.00x |
| 10 | ETH/USD | 74.197 | 1638.36 | +0.18% | 1.33x |
| 11 | ADA/USD | 73.924 | 0.130355 | +0.08% | 1.74x |
| 12 | XDG/USD | 67.030 | 0.0479084 | -0.14% | 1.94x |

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

- Persisted scans: 6056; predictions: 58692; observations: 3657422.
- Matured sampled outcomes across 1/6/24/48h: 180630; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1260 (sampled only; not a success-rate estimate).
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

**Writer:** 52976161306 · **Generation:** 6056 · **Legacy run:** 52976161306
**Main quote time:** 2026-12-31T13:56:30.048690+00:00 · **Legacy report time:** 2026-12-31T13:57:16.990633+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003748 | 111.49 | +0.29% | 4.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1062.4 | 108.91 | +0.17% | 1.99x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.08232 | 108.82 | +0.34% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DASH/USD | 36.155 | 91.56 | -0.62% | 1.83x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 70.96 | 90.45 | +0.13% | 0.12x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD ⭐ | 41.6 | 89.48 | +0.12% | 2.00x | STRONG 90/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD ⭐ | 0.130355 | 81.73 | +0.08% | 1.74x | STRONG 86/100 | HIGH 55/100 | Watch |
| 8 | CC/USD | 0.10175 | 79.19 | -1.42% | 1.39x | MODERATE 60/100 | HIGH 65/100 | Do nothing |
| 9 | ETH/USD ⭐ | 1638.36 | 78.40 | +0.18% | 1.33x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 62.55 | 78.07 | +0.03% | 0.82x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0479084 | 75.70 | -0.14% | 1.94x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | NEAR/USD | 2.6503 | 73.99 | -0.13% | 0.52x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003745 | 100.00 | +0.29% | 4.48x | 7434 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1062.05 | 95.03 | +0.17% | 1.99x | 50073 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.08246 | 90.08 | +0.34% | 2.02x | 20078 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 41.61 | 90.06 | +0.12% | 2.00x | 19747 | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1638.54 | 86.83 | +0.18% | 1.33x | 50792 | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | ATOM/USD | 0.9942 | 85.50 | +0.31% | 3.18x | 2817 | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 7 | ADA/USD ⭐ | 0.130315 | 81.77 | +0.08% | 1.74x | 9886 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, ZEC/USD, STRK/USD, LTC/USD, ADA/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
