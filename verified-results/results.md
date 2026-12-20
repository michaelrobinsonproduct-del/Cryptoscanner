# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T11:16:36.915772+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50617396887
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d480c62205e24344133239e2fbdc1c9303e8c361 (atomic ledger/results publication)
**Ledger generation:** 4776 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1112 | 95.832 | 82.703 | +6.43% | +0.25% | 2.19x | 9.0 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 29.949 | 88.436 | 74.697 | +4.81% | +0.80% | 1.97x | 18.1 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PIEVERSE/USD | 3.7869 | 80.367 | 54.264 | +5.32% | +4.07% | 1.58x | 33.9 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6363 | 74.377 | 64.320 | +5.98% | +2.87% | 0.57x | 18.9 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.12034 | 65.767 | 65.042 | +6.16% | +1.68% | 0.23x | 25.9 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.158 | 59.551 | 46.959 | +2.73% | -0.44% | 2.48x | 6.3 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03943 | 45.751 | 45.046 | +1.08% | +0.15% | 0.99x | 2.5 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 8 | EIGEN/USD | 0.0866 | 43.409 | 32.986 | +2.49% | -0.92% | 18.98x | 34.7 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4869 | 41.087 | 38.517 | +1.67% | +0.69% | 0.91x | 18.9 | 2026-12-20T11:16:29.580256+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 82.703 | 0.1112 | +0.25% | 2.19x |
| 2 | VVV/USD | 74.697 | 29.949 | +0.80% | 1.97x |
| 3 | USELESS/USD | 65.042 | 0.12034 | +1.68% | 0.23x |
| 4 | PROS/USD | 64.320 | 0.6363 | +2.87% | 0.57x |
| 5 | PIEVERSE/USD | 54.264 | 3.7869 | +4.07% | 1.58x |
| 6 | PONS/USD | 46.959 | 0.158 | -0.44% | 2.48x |
| 7 | NIGHT/USD | 45.046 | 0.03943 | +0.15% | 0.99x |
| 8 | PEARL/USD | 38.517 | 1.4869 | +0.69% | 0.91x |
| 9 | EIGEN/USD | 32.986 | 0.0866 | -0.92% | 18.98x |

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

- Persisted scans: 4776; predictions: 46964; observations: 2885874.
- Matured sampled outcomes across 1/6/24/48h: 138688; gap abstentions: 45659. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50617396887 · **Generation:** 4776 · **Legacy run:** 50617396887
**Main quote time:** 2026-12-20T11:16:36.915772+00:00 · **Legacy report time:** 2026-12-20T11:17:06.593255+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1112 | 95.83 | +0.25% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 29.949 | 88.44 | +0.80% | 1.97x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 3.7869 | 80.37 | +4.07% | 1.58x | STRONG 85/100 | VERY_HIGH 82/100 | Watch |
| 4 | PROS/USD | 0.6363 | 74.38 | +2.87% | 0.57x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 5 | USELESS/USD | 0.12034 | 65.77 | +1.68% | 0.23x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 6 | PONS/USD | 0.158 | 59.55 | -0.44% | 2.48x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 7 | NIGHT/USD | 0.03943 | 45.75 | +0.15% | 0.99x | WEAK 43/100 | HIGH 62/100 | Watch |
| 8 | EIGEN/USD | 0.0866 | 43.41 | -0.92% | 18.98x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 9 | PEARL/USD | 1.4869 | 41.09 | +0.69% | 0.91x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.886 | 100.00 | +0.80% | 1.97x | 7942 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.11104 | 82.82 | +0.25% | 2.19x | 6584 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 3.7869 | 82.69 | +4.07% | 1.58x | 3352 | STRONG 81/100 | EXTREME 92/100 | Do nothing |

**Same-run overlap:** ALGO/USD, VVV/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
