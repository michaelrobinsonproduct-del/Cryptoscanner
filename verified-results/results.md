# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T20:57:23.220812+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50385536469
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc8a5bfee22a8f077187744c1d2ad18c6565ae07 (atomic ledger/results publication)
**Ledger generation:** 4617 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.62 | 100.850 | 88.302 | +4.98% | -0.08% | 2.29x | 3.0 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 27.541 | 91.286 | 90.230 | +5.58% | -0.27% | 1.24x | 7.6 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | UNI/USD | 4.2733 | 89.980 | 81.097 | +7.54% | +0.46% | 1.66x | 7.3 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.68834 | 86.845 | 75.011 | +3.21% | -0.63% | 30.16x | 3.3 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5844 | 85.155 | 86.406 | +4.73% | +0.12% | 0.81x | 3.4 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0474814 | 80.480 | 80.015 | +4.07% | -0.02% | 1.05x | 0.2 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1494.39 | 79.616 | 83.652 | +4.11% | -0.25% | 0.72x | 0.2 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3352 | 78.025 | 86.161 | +4.73% | -0.04% | 0.21x | 3.9 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.76877 | 76.285 | 61.655 | +0.98% | -0.07% | 2.51x | 0.4 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 10 | MON/USD | 0.00875 | 76.072 | 83.377 | +9.79% | -0.46% | 0.50x | 22.9 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | WEAK 33/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | PUMP/USD | 0.002744 | 72.111 | 81.606 | +8.89% | -0.11% | 0.11x | 7.3 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 45549.6 | 70.389 | 67.105 | +1.73% | -0.05% | 1.36x | 0.0 | 2026-12-18T20:57:14.781646+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.230 | 27.541 | -0.27% | 1.24x |
| 2 | HYPE/USD | 88.302 | 65.62 | -0.08% | 2.29x |
| 3 | SUI/USD | 86.406 | 0.5844 | +0.12% | 0.81x |
| 4 | NEAR/USD | 86.161 | 2.3352 | -0.04% | 0.21x |
| 5 | ETH/USD | 83.652 | 1494.39 | -0.25% | 0.72x |
| 6 | MON/USD | 83.377 | 0.00875 | -0.46% | 0.50x |
| 7 | PUMP/USD | 81.606 | 0.002744 | -0.11% | 0.11x |
| 8 | UNI/USD | 81.097 | 4.2733 | +0.46% | 1.66x |
| 9 | XDG/USD | 80.015 | 0.0474814 | -0.02% | 1.05x |
| 10 | LINK/USD | 75.011 | 7.68834 | -0.63% | 30.16x |
| 11 | XBT/USD | 67.105 | 45549.6 | -0.05% | 1.36x |
| 12 | XRP/USD | 61.655 | 0.76877 | -0.07% | 2.51x |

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

- Persisted scans: 4617; predictions: 45268; observations: 2790173.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42323. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50385536469 · **Generation:** 4617 · **Legacy run:** 50385536469
**Main quote time:** 2026-12-18T20:57:23.220812+00:00 · **Legacy report time:** 2026-12-18T20:57:55.649879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 65.62 | 100.85 | -0.08% | 2.29x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 27.541 | 91.29 | -0.27% | 1.24x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | UNI/USD ⭐ | 4.2733 | 89.98 | +0.46% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD | 7.68834 | 86.85 | -0.63% | 30.16x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5844 | 85.15 | +0.12% | 0.81x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | XDG/USD | 0.0474814 | 80.48 | -0.02% | 1.05x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1494.39 | 79.62 | -0.25% | 0.72x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | NEAR/USD | 2.3352 | 78.03 | -0.04% | 0.21x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.76877 | 76.28 | -0.07% | 2.51x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 10 | MON/USD | 0.00875 | 76.07 | -0.46% | 0.50x | WEAK 33/100 | EXTREME 88/100 | Do nothing |
| 11 | PUMP/USD | 0.002744 | 72.11 | -0.11% | 0.11x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 45549.6 | 70.39 | -0.05% | 1.36x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.2733 | 81.73 | +0.46% | 1.66x | 5778 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD | 0.235 | 78.35 | +0.51% | 1.79x | 5563 | STRONG 79/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
