# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T19:40:25.498452+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49886045288
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 721a0956f90341b72613c08817ef827f6b608887 (atomic ledger/results publication)
**Ledger generation:** 4415 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.744 | 84.082 | 89.798 | +7.50% | -0.08% | 0.47x | 8.9 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZRO/USD | 0.639 | 81.637 | 69.748 | +5.97% | -0.62% | 4.70x | 15.6 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XMR/USD | 352.39 | 77.593 | 57.761 | +0.88% | +0.97% | 2.86x | 6.8 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SENT/USD | 0.024775 | 70.037 | 69.688 | +9.25% | +1.81% | 0.13x | 12.6 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | TAO/USD | 149.7003 | 67.045 | 77.057 | +3.66% | -0.44% | 0.22x | 7.2 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | FARTCOIN/USD | 0.06145 | 66.510 | 70.219 | +5.66% | +0.49% | 0.38x | 13.0 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 630.13 | 65.644 | 67.909 | +2.13% | +0.44% | 0.56x | 4.0 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.597e-06 | 58.815 | 71.510 | +4.05% | -0.80% | 0.13x | 5.6 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LTC/USD | 40.83 | 57.541 | 57.568 | +0.54% | -0.17% | 1.08x | 2.4 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HYPE/USD | 62.93 | 57.455 | 63.568 | +1.45% | -0.36% | 0.57x | 3.2 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.1 | 57.143 | 61.300 | +3.73% | -0.89% | 1.03x | 20.0 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 2.27 | 55.151 | 66.702 | +5.48% | -0.53% | 0.11x | 13.2 | 2026-12-16T19:40:18.733610+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.798 | 24.744 | -0.08% | 0.47x |
| 2 | TAO/USD | 77.057 | 149.7003 | -0.44% | 0.22x |
| 3 | PEPE/USD | 71.510 | 3.597e-06 | -0.80% | 0.13x |
| 4 | FARTCOIN/USD | 70.219 | 0.06145 | +0.49% | 0.38x |
| 5 | ZRO/USD | 69.748 | 0.639 | -0.62% | 4.70x |
| 6 | SENT/USD | 69.688 | 0.024775 | +1.81% | 0.13x |
| 7 | ZEC/USD | 67.909 | 630.13 | +0.44% | 0.56x |
| 8 | LIGHTER/USD | 66.702 | 2.27 | -0.53% | 0.11x |
| 9 | HYPE/USD | 63.568 | 62.93 | -0.36% | 0.57x |
| 10 | ENA/USD | 61.300 | 0.1 | -0.89% | 1.03x |
| 11 | XMR/USD | 57.761 | 352.39 | +0.97% | 2.86x |
| 12 | LTC/USD | 57.568 | 40.83 | -0.17% | 1.08x |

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

- Persisted scans: 4415; predictions: 42865; observations: 2669068.
- Matured sampled outcomes across 1/6/24/48h: 126152; gap abstentions: 40275. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49886045288 · **Generation:** 4415 · **Legacy run:** 49886045288
**Main quote time:** 2026-12-16T19:40:25.498452+00:00 · **Legacy report time:** 2026-12-16T19:41:02.215991+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.744 | 84.08 | -0.08% | 0.47x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZRO/USD | 0.639 | 81.64 | -0.62% | 4.70x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 3 | XMR/USD | 352.39 | 77.59 | +0.97% | 2.86x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | SENT/USD | 0.024775 | 70.04 | +1.81% | 0.13x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 5 | TAO/USD | 149.7003 | 67.04 | -0.44% | 0.22x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | FARTCOIN/USD | 0.06145 | 66.51 | +0.49% | 0.38x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 630.13 | 65.64 | +0.44% | 0.56x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.597e-06 | 58.82 | -0.80% | 0.13x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LTC/USD | 40.83 | 57.54 | -0.17% | 1.08x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | HYPE/USD | 62.93 | 57.45 | -0.36% | 0.57x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ENA/USD | 0.1 | 57.14 | -0.89% | 1.03x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 12 | LIGHTER/USD | 2.27 | 55.15 | -0.53% | 0.11x | WEAK 28/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
