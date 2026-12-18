# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T18:36:00.918992+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50360705580
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7c4fd7b9d5de5b36b00fcf31620689a7126544f1 (atomic ledger/results publication)
**Ledger generation:** 4609 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.39 | 100.799 | 86.486 | +4.61% | -0.14% | 9.80x | 1.5 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 27.363 | 94.328 | 84.693 | +4.90% | -1.07% | 3.06x | 9.1 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | STRONG 77/100 | HIGH 65/100 | Watch | WATCH |
| 3 | SUI/USD | 0.586 | 90.278 | 88.418 | +5.02% | +0.26% | 1.06x | 3.4 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | MON/USD | 0.00873 | 85.063 | 90.722 | +9.54% | +0.23% | 0.32x | 11.5 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04415 | 83.636 | 74.006 | +8.37% | +2.01% | 0.96x | 11.3 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ETH/USD | 1503.96 | 83.442 | 88.386 | +4.77% | +0.10% | 0.46x | 0.1 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3338 | 82.603 | 85.506 | +4.66% | -0.01% | 0.72x | 4.3 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0475287 | 80.601 | 80.980 | +4.17% | +0.40% | 0.76x | 0.4 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.77384 | 77.874 | 83.591 | +4.36% | +0.30% | 0.28x | 3.8 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002729 | 76.472 | 80.570 | +8.29% | +0.22% | 0.48x | 3.7 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 57.71 | 74.597 | 75.122 | +3.00% | +0.26% | 0.82x | 1.7 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 45875.4 | 72.701 | 72.199 | +2.46% | +0.07% | 1.01x | 0.0 | 2026-12-18T18:35:55.023194+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.722 | 0.00873 | +0.23% | 0.32x |
| 2 | SUI/USD | 88.418 | 0.586 | +0.26% | 1.06x |
| 3 | ETH/USD | 88.386 | 1503.96 | +0.10% | 0.46x |
| 4 | HYPE/USD | 86.486 | 65.39 | -0.14% | 9.80x |
| 5 | NEAR/USD | 85.506 | 2.3338 | -0.01% | 0.72x |
| 6 | VVV/USD | 84.693 | 27.363 | -1.07% | 3.06x |
| 7 | LINK/USD | 83.591 | 7.77384 | +0.30% | 0.28x |
| 8 | XDG/USD | 80.980 | 0.0475287 | +0.40% | 0.76x |
| 9 | PUMP/USD | 80.570 | 0.002729 | +0.22% | 0.48x |
| 10 | SOL/USD | 75.122 | 57.71 | +0.26% | 0.82x |
| 11 | STRK/USD | 74.006 | 0.04415 | +2.01% | 0.96x |
| 12 | XBT/USD | 72.199 | 45875.4 | +0.07% | 1.01x |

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

- Persisted scans: 4609; predictions: 45172; observations: 2785357.
- Matured sampled outcomes across 1/6/24/48h: 134712; gap abstentions: 42026. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50360705580 · **Generation:** 4609 · **Legacy run:** 50360705580
**Main quote time:** 2026-12-18T18:36:00.918992+00:00 · **Legacy report time:** 2026-12-18T18:36:37.241122+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 65.39 | 100.80 | -0.14% | 9.80x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 27.363 | 94.33 | -1.07% | 3.06x | STRONG 77/100 | HIGH 65/100 | Watch |
| 3 | SUI/USD ⭐ | 0.586 | 90.28 | +0.26% | 1.06x | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | MON/USD | 0.00873 | 85.06 | +0.23% | 0.32x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 5 | STRK/USD | 0.04415 | 83.64 | +2.01% | 0.96x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 6 | ETH/USD | 1503.96 | 83.44 | +0.10% | 0.46x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.3338 | 82.60 | -0.01% | 0.72x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | XDG/USD | 0.0475287 | 80.60 | +0.40% | 0.76x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.77384 | 77.87 | +0.30% | 0.28x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 10 | PUMP/USD | 0.002729 | 76.47 | +0.22% | 0.48x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 57.71 | 74.60 | +0.26% | 0.82x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD ⭐ | 45875.4 | 72.70 | +0.07% | 1.01x | STRONG 71/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.586 | 97.58 | +0.26% | 1.06x | 6838 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD | 120.72 | 91.24 | +0.22% | 2.85x | 4226 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.07606 | 88.32 | +0.05% | 1.31x | 7281 | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 45854 | 81.16 | +0.07% | 1.01x | 178518 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SUI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
