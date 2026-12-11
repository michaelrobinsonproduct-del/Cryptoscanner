# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T12:05:00.853680+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48778157299
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c41cd108d8f0b82333193d294a58838a3c193a2 (atomic ledger/results publication)
**Ledger generation:** 3790 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.5 | 67.203 | 62.761 | +1.30% | -0.52% | 1.70x | 2.7 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.120691 | 65.447 | 72.503 | +2.90% | -0.05% | 0.32x | 2.8 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PAXG/USD | 3706.13 | 63.965 | 48.720 | +1.58% | +0.05% | 27.76x | 1.7 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09772 | 62.715 | 59.334 | +1.20% | -0.54% | 1.61x | 8.2 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5492 | 60.879 | 53.870 | +3.02% | +0.22% | 1.59x | 1.8 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | CAP/USD | 0.104695 | 59.464 | 67.193 | +4.37% | -0.33% | 0.39x | 6.0 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SENT/USD | 0.02462 | 59.036 | 69.565 | +6.08% | -0.71% | 0.30x | 8.1 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | GBP/USD | 1.2954 | 58.878 | 57.624 | +0.39% | -0.02% | 1.14x | 0.2 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | POL/USD | 0.06244 | 58.679 | 46.743 | +2.14% | +0.29% | 2.05x | 1.6 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.6313 | 57.809 | 55.354 | +0.48% | +0.04% | 1.23x | 6.1 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0473047 | 55.642 | 56.046 | +0.87% | +0.07% | 0.92x | 0.2 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5771 | 54.186 | 62.605 | +1.21% | +0.05% | 0.13x | 1.7 | 2026-12-11T12:04:53.261308+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 72.503 | 0.120691 | -0.05% | 0.32x |
| 2 | SENT/USD | 69.565 | 0.02462 | -0.71% | 0.30x |
| 3 | CAP/USD | 67.193 | 0.104695 | -0.33% | 0.39x |
| 4 | LTC/USD | 62.761 | 36.5 | -0.52% | 1.70x |
| 5 | SUI/USD | 62.605 | 0.5771 | +0.05% | 0.13x |
| 6 | ALGO/USD | 59.334 | 0.09772 | -0.54% | 1.61x |
| 7 | GBP/USD | 57.624 | 1.2954 | -0.02% | 1.14x |
| 8 | XDG/USD | 56.046 | 0.0473047 | +0.07% | 0.92x |
| 9 | NEAR/USD | 55.354 | 2.6313 | +0.04% | 1.23x |
| 10 | DOT/USD | 53.870 | 0.5492 | +0.22% | 1.59x |
| 11 | PAXG/USD | 48.720 | 3706.13 | +0.05% | 27.76x |
| 12 | POL/USD | 46.743 | 0.06244 | +0.29% | 2.05x |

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

- Persisted scans: 3790; predictions: 35731; observations: 2294183.
- Matured sampled outcomes across 1/6/24/48h: 102068; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48778157299 · **Generation:** 3790 · **Legacy run:** 48778157299
**Main quote time:** 2026-12-11T12:05:00.853680+00:00 · **Legacy report time:** 2026-12-11T12:05:35.813932+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 36.5 | 67.20 | -0.52% | 1.70x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.120691 | 65.45 | -0.05% | 0.32x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 3 | PAXG/USD | 3706.13 | 63.96 | +0.05% | 27.76x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD | 0.09772 | 62.71 | -0.54% | 1.61x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | DOT/USD ⭐ | 0.5492 | 60.88 | +0.22% | 1.59x | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 6 | CAP/USD | 0.104695 | 59.46 | -0.33% | 0.39x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | SENT/USD | 0.02462 | 59.04 | -0.71% | 0.30x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 8 | GBP/USD | 1.2954 | 58.88 | -0.02% | 1.14x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | POL/USD | 0.06244 | 58.68 | +0.29% | 2.05x | STRONG 84/100 | HIGH 60/100 | Watch |
| 10 | NEAR/USD | 2.6313 | 57.81 | +0.04% | 1.23x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0473047 | 55.64 | +0.07% | 0.92x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5771 | 54.19 | +0.05% | 0.13x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1187 | 73.68 | +0.59% | 1.17x | 5042 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 2 | DOT/USD ⭐ | 0.5479 | 61.97 | +0.24% | 1.94x | 11295 | STRONG 86/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
