# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T12:35:10.713444+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50294694728
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8876dc16562f23740f8a1d1efbf6517a6e725892 (atomic ledger/results publication)
**Ledger generation:** 4586 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.101433 | 108.245 | 86.533 | +10.52% | +3.88% | 1.23x | 9.8 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.28 | 88.188 | 72.487 | +2.83% | +0.14% | 4.83x | 4.7 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002629 | 82.675 | 67.104 | +4.33% | +0.11% | 4.82x | 3.8 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2615 | 79.510 | 63.624 | +1.42% | +0.18% | 3.51x | 2.7 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5624 | 75.878 | 59.630 | +0.79% | +0.25% | 11.54x | 1.8 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XMR/USD | 359.45 | 69.482 | 53.199 | +0.48% | +0.26% | 3.73x | 10.3 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.07598 | 66.000 | 65.895 | +3.81% | -0.20% | 1.11x | 1.3 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0458912 | 64.478 | 56.225 | +0.58% | +0.06% | 1.80x | 0.8 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LINK/USD | 7.55628 | 57.889 | 61.919 | +1.44% | -0.02% | 0.61x | 2.4 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.1039 | 57.469 | 61.834 | +1.80% | -0.39% | 0.76x | 11.6 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.761e-06 | 44.075 | 45.516 | +0.29% | +0.11% | 0.80x | 2.7 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRX/USD | 0.280982 | 40.217 | 47.811 | +1.00% | -0.11% | 0.29x | 0.0 | 2026-12-18T12:35:02.194308+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 86.533 | 0.101433 | +3.88% | 1.23x |
| 2 | HYPE/USD | 72.487 | 64.28 | +0.14% | 4.83x |
| 3 | PUMP/USD | 67.104 | 0.002629 | +0.11% | 4.82x |
| 4 | CC/USD | 65.895 | 0.07598 | -0.20% | 1.11x |
| 5 | NEAR/USD | 63.624 | 2.2615 | +0.18% | 3.51x |
| 6 | LINK/USD | 61.919 | 7.55628 | -0.02% | 0.61x |
| 7 | ALGO/USD | 61.834 | 0.1039 | -0.39% | 0.76x |
| 8 | SUI/USD | 59.630 | 0.5624 | +0.25% | 11.54x |
| 9 | XDG/USD | 56.225 | 0.0458912 | +0.06% | 1.80x |
| 10 | XMR/USD | 53.199 | 359.45 | +0.26% | 3.73x |
| 11 | TRX/USD | 47.811 | 0.280982 | -0.11% | 0.29x |
| 12 | PEPE/USD | 45.516 | 3.761e-06 | +0.11% | 0.80x |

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

- Persisted scans: 4586; predictions: 44901; observations: 2771523.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41075. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50294694728 · **Generation:** 4586 · **Legacy run:** 50294694728
**Main quote time:** 2026-12-18T12:35:10.713444+00:00 · **Legacy report time:** 2026-12-18T12:35:49.545500+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.101433 | 108.24 | +3.88% | 1.23x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 2 | HYPE/USD ⭐ | 64.28 | 88.19 | +0.14% | 4.83x | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002629 | 82.68 | +0.11% | 4.82x | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2615 | 79.51 | +0.18% | 3.51x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5624 | 75.88 | +0.25% | 11.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD | 359.45 | 69.48 | +0.26% | 3.73x | STRONG 85/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.07598 | 66.00 | -0.20% | 1.11x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0458912 | 64.48 | +0.06% | 1.80x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 9 | LINK/USD | 7.55628 | 57.89 | -0.02% | 0.61x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ALGO/USD | 0.1039 | 57.47 | -0.39% | 0.76x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | PEPE/USD | 3.761e-06 | 44.07 | +0.11% | 0.80x | WEAK 42/100 | HIGH 62/100 | Watch |
| 12 | TRX/USD | 0.280982 | 40.22 | -0.11% | 0.29x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.29 | 91.48 | +0.14% | 4.83x | 15677 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.099546 | 88.60 | +3.88% | 1.23x | 19765 | STRONG 74/100 | EXTREME 94/100 | Do nothing |
| 3 | PUMP/USD ⭐ | 0.002633 | 83.61 | +0.11% | 4.82x | 3138 | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.267 | 74.37 | +0.18% | 3.51x | 14584 | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5624 | 66.66 | +0.25% | 11.54x | 7933 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD, HYPE/USD, PUMP/USD, NEAR/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
