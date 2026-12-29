# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T14:03:55.722212+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52536178901
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 93df097d03203166c8f2fe019515b51772fb345d (atomic ledger/results publication)
**Ledger generation:** 5811 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05736 | 85.584 | 70.794 | +5.25% | +0.25% | 2.36x | 14.0 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 38.248 | 78.677 | 80.285 | +4.17% | -0.54% | 1.11x | 7.8 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CC/USD | 0.09325 | 77.728 | 82.843 | +5.37% | -0.44% | 0.71x | 1.1 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003349 | 69.061 | 70.589 | +5.61% | +0.30% | 0.70x | 9.0 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | ZEC/USD | 820.06 | 66.334 | 55.766 | +0.37% | +0.24% | 1.93x | 3.7 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 396.04 | 64.339 | 50.518 | +0.72% | +0.91% | 1.93x | 0.3 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2207 | 55.253 | 57.121 | +0.66% | -0.44% | 1.03x | 5.0 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10781 | 47.819 | 47.743 | +1.13% | -0.24% | 1.13x | 11.1 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | FIL/USD | 0.4359 | 46.454 | 55.186 | +4.08% | -0.11% | 0.18x | 9.2 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.101714 | 36.552 | 45.980 | +1.93% | -2.34% | 1.23x | 6.1 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.28622 | 34.859 | 42.028 | +0.68% | +0.07% | 0.25x | 0.3 | 2026-12-29T14:03:46.808141+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 82.843 | 0.09325 | -0.44% | 0.71x |
| 2 | VVV/USD | 80.285 | 38.248 | -0.54% | 1.11x |
| 3 | STRK/USD | 70.794 | 0.05736 | +0.25% | 2.36x |
| 4 | PENGU/USD | 70.589 | 0.003349 | +0.30% | 0.70x |
| 5 | NEAR/USD | 57.121 | 2.2207 | -0.44% | 1.03x |
| 6 | ZEC/USD | 55.766 | 820.06 | +0.24% | 1.93x |
| 7 | FIL/USD | 55.186 | 0.4359 | -0.11% | 0.18x |
| 8 | XMR/USD | 50.518 | 396.04 | +0.91% | 1.93x |
| 9 | ALGO/USD | 47.743 | 0.10781 | -0.24% | 1.13x |
| 10 | CAP/USD | 45.980 | 0.101714 | -2.34% | 1.23x |
| 11 | TRX/USD | 42.028 | 0.28622 | +0.07% | 0.25x |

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

- Persisted scans: 5811; predictions: 55809; observations: 3509272.
- Matured sampled outcomes across 1/6/24/48h: 169865; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52536178901 · **Generation:** 5811 · **Legacy run:** 52536178901
**Main quote time:** 2026-12-29T14:03:55.722212+00:00 · **Legacy report time:** 2026-12-29T14:04:27.878403+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05736 | 85.58 | +0.25% | 2.36x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD | 38.248 | 78.68 | -0.54% | 1.11x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | CC/USD | 0.09325 | 77.73 | -0.44% | 0.71x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | PENGU/USD | 0.003349 | 69.06 | +0.30% | 0.70x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 5 | ZEC/USD | 820.06 | 66.33 | +0.24% | 1.93x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 396.04 | 64.34 | +0.91% | 1.93x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2207 | 55.25 | -0.44% | 1.03x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.10781 | 47.82 | -0.24% | 1.13x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | FIL/USD | 0.4359 | 46.45 | -0.11% | 0.18x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 10 | CAP/USD | 0.101714 | 36.55 | -2.34% | 1.23x | WEAK 28/100 | VERY_HIGH 77/100 | Do nothing |
| 11 | TRX/USD | 0.28622 | 34.86 | +0.07% | 0.25x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0574 | 82.79 | +0.25% | 2.36x | 7518 | STRONG 96/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
