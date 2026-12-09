# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T23:44:46.402346+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48432546992
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2afd2a213073f6834f397691862bfa06c38bbb00 (atomic ledger/results publication)
**Ledger generation:** 3605 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50555 | 100.209 | 99.990 | +6.90% | +0.50% | 0.77x | 0.0 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1514.18 | 93.413 | 97.015 | +6.01% | +0.34% | 0.47x | 0.1 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 64.71 | 93.106 | 97.681 | +9.09% | +0.77% | 0.16x | 4.6 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 24.856 | 90.263 | 86.100 | +8.08% | +0.51% | 1.16x | 12.1 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.8163 | 89.939 | 79.119 | +3.52% | +0.39% | 1.89x | 1.1 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.6006 | 83.787 | 66.020 | +1.69% | +0.55% | 8.99x | 1.7 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 62.43 | 83.178 | 86.454 | +4.61% | +0.58% | 0.38x | 1.6 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.093316 | 82.749 | 79.756 | +11.92% | +0.77% | 0.91x | 9.0 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.58006 | 77.489 | 83.014 | +4.32% | +0.49% | 0.20x | 4.5 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 358.68 | 75.586 | 73.341 | +3.42% | +0.64% | 0.90x | 11.2 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.049493 | 74.815 | 68.789 | +2.00% | +0.58% | 1.31x | 0.4 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.07657 | 73.828 | 80.026 | +8.84% | +0.26% | 0.25x | 17.0 | 2026-12-09T23:44:38.097918+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50555 | +0.50% | 0.77x |
| 2 | HYPE/USD | 97.681 | 64.71 | +0.77% | 0.16x |
| 3 | ETH/USD | 97.015 | 1514.18 | +0.34% | 0.47x |
| 4 | SOL/USD | 86.454 | 62.43 | +0.58% | 0.38x |
| 5 | VVV/USD | 86.100 | 24.856 | +0.51% | 1.16x |
| 6 | LINK/USD | 83.014 | 7.58006 | +0.49% | 0.20x |
| 7 | TRUST/USD | 80.026 | 0.07657 | +0.26% | 0.25x |
| 8 | CAP/USD | 79.756 | 0.093316 | +0.77% | 0.91x |
| 9 | XRP/USD | 79.119 | 0.8163 | +0.39% | 1.89x |
| 10 | XMR/USD | 73.341 | 358.68 | +0.64% | 0.90x |
| 11 | XDG/USD | 68.789 | 0.049493 | +0.58% | 1.31x |
| 12 | SUI/USD | 66.020 | 0.6006 | +0.55% | 8.99x |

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

- Persisted scans: 3605; predictions: 33988; observations: 2184356.
- Matured sampled outcomes across 1/6/24/48h: 95378; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48432546992 · **Generation:** 3605 · **Legacy run:** 48432546992
**Main quote time:** 2026-12-09T23:44:46.402346+00:00 · **Legacy report time:** 2026-12-09T23:45:16.155238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50555 | 100.21 | +0.50% | 0.77x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD | 1514.18 | 93.41 | +0.34% | 0.47x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 64.71 | 93.11 | +0.77% | 0.16x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD ⭐ | 24.856 | 90.26 | +0.51% | 1.16x | STRONG 85/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD ⭐ | 0.8163 | 89.94 | +0.39% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD | 0.6006 | 83.79 | +0.55% | 8.99x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD | 62.43 | 83.18 | +0.58% | 0.38x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD ⭐ | 0.093316 | 82.75 | +0.77% | 0.91x | STRONG 81/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.58006 | 77.49 | +0.49% | 0.20x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 358.68 | 75.59 | +0.64% | 0.90x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.049493 | 74.81 | +0.58% | 1.31x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | TRUST/USD | 0.07657 | 73.83 | +0.26% | 0.25x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.81656 | 98.37 | +0.52% | 2.02x | 36029 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.869 | 91.13 | +1.44% | 2.62x | 8768 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.093537 | 78.12 | +0.37% | 1.36x | 14161 | STRONG 89/100 | HIGH 61/100 | Watch |

**Same-run overlap:** VVV/USD, XRP/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
