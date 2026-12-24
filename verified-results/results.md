# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T14:55:53.659160+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51608301935
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 829240d88cbb34607bcd4de8dfaabdc355adc25b (atomic ledger/results publication)
**Ledger generation:** 5284 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 774.35 | 124.590 | 96.575 | +8.80% | +2.60% | 3.50x | 6.9 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.81358 | 115.015 | 90.478 | +5.08% | +2.05% | 2.43x | 0.1 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.003012 | 105.958 | 85.422 | +7.88% | +1.11% | 4.05x | 10.0 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 61.07 | 97.097 | 75.962 | +3.23% | +1.23% | 2.52x | 3.3 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1572.46 | 94.610 | 76.235 | +3.14% | +0.67% | 2.86x | 1.5 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ENA/USD | 0.1319 | 94.496 | 81.065 | +4.68% | +1.15% | 1.77x | 7.6 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 48925 | 93.605 | 83.589 | +4.09% | +1.14% | 1.43x | 0.0 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 8 | INJ/USD | 5.308 | 90.926 | 74.886 | +6.25% | +0.21% | 8.13x | 7.5 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | NEAR/USD | 2.2583 | 89.039 | 67.272 | +2.04% | +1.35% | 4.25x | 4.0 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | VVV/USD | 33.92 | 81.556 | 84.005 | +4.69% | -0.09% | 0.80x | 7.7 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0505655 | 67.838 | 65.391 | +1.66% | +0.65% | 0.92x | 2.5 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BNB/USD | 464.82 | 67.381 | 51.278 | +2.47% | +0.68% | 2.27x | 2.8 | 2026-12-24T14:55:45.175536+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.575 | 774.35 | +2.60% | 3.50x |
| 2 | XRP/USD | 90.478 | 0.81358 | +2.05% | 2.43x |
| 3 | PUMP/USD | 85.422 | 0.003012 | +1.11% | 4.05x |
| 4 | VVV/USD | 84.005 | 33.92 | -0.09% | 0.80x |
| 5 | XBT/USD | 83.589 | 48925 | +1.14% | 1.43x |
| 6 | ENA/USD | 81.065 | 0.1319 | +1.15% | 1.77x |
| 7 | ETH/USD | 76.235 | 1572.46 | +0.67% | 2.86x |
| 8 | SOL/USD | 75.962 | 61.07 | +1.23% | 2.52x |
| 9 | INJ/USD | 74.886 | 5.308 | +0.21% | 8.13x |
| 10 | NEAR/USD | 67.272 | 2.2583 | +1.35% | 4.25x |
| 11 | XDG/USD | 65.391 | 0.0505655 | +0.65% | 0.92x |
| 12 | BNB/USD | 51.278 | 464.82 | +0.68% | 2.27x |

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

- Persisted scans: 5284; predictions: 51150; observations: 3191065.
- Matured sampled outcomes across 1/6/24/48h: 151300; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1116 (sampled only; not a success-rate estimate).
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

**Writer:** 51608301935 · **Generation:** 5284 · **Legacy run:** 51608301935
**Main quote time:** 2026-12-24T14:55:53.659160+00:00 · **Legacy report time:** 2026-12-24T14:56:24.646556+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 774.35 | 124.59 | +2.60% | 3.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81358 | 115.01 | +2.05% | 2.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003012 | 105.96 | +1.11% | 4.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 61.07 | 97.10 | +1.23% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1572.46 | 94.61 | +0.67% | 2.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ENA/USD ⭐ | 0.1319 | 94.50 | +1.15% | 1.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 48925 | 93.60 | +1.14% | 1.43x | STRONG 100/100 | HIGH 55/100 | Watch |
| 8 | INJ/USD ⭐ | 5.308 | 90.93 | +0.21% | 8.13x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 9 | NEAR/USD | 2.2583 | 89.04 | +1.35% | 4.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | VVV/USD | 33.92 | 81.56 | -0.09% | 0.80x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.0505655 | 67.84 | +0.65% | 0.92x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | BNB/USD | 464.82 | 67.38 | +0.68% | 2.27x | STRONG 89/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48999.9 | 100.00 | +1.14% | 1.43x | 138763 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.81413 | 100.00 | +2.05% | 2.43x | 24576 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 775.45 | 100.00 | +2.60% | 3.50x | 38115 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 61.17 | 99.24 | +1.23% | 2.52x | 30761 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1574.32 | 95.56 | +0.67% | 2.86x | 45764 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD | 0.06298 | 92.11 | +3.00% | 2.73x | 6493 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 7 | PUMP/USD ⭐ | 0.003021 | 90.59 | +1.11% | 4.05x | 7182 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ENA/USD ⭐ | 0.132 | 90.00 | +1.15% | 1.77x | 6746 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 9 | HBAR/USD | 0.04779 | 89.42 | +1.29% | 1.32x | 3776 | STRONG 90/100 | HIGH 60/100 | Watch |
| 10 | MON/USD | 0.00876 | 86.70 | +1.98% | 3.65x | 3777 | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 11 | INJ/USD ⭐ | 5.314 | 85.29 | +0.21% | 8.13x | 3232 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 12 | ADA/USD | 0.131244 | 78.07 | +0.95% | 1.74x | 6486 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, XRP/USD, PUMP/USD, SOL/USD, ETH/USD, ENA/USD, XBT/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
