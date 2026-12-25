# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T19:11:39.159269+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51833635069
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d954f8e6de0fe09041988c132510fa690a18f466 (atomic ledger/results publication)
**Ledger generation:** 5403 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 399.23 | 83.278 | 79.454 | +3.92% | +0.26% | 1.25x | 6.0 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.08632 | 81.631 | 68.512 | +4.63% | -0.30% | 2.46x | 5.8 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71192 | 80.094 | 82.367 | +8.16% | -0.10% | 0.82x | 13.1 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | CAP/USD | 0.104388 | 75.316 | 76.308 | +8.91% | +1.25% | 0.28x | 13.1 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03785 | 69.240 | 66.535 | +4.24% | +0.03% | 1.26x | 2.6 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 49359.1 | 60.003 | 57.496 | +0.36% | -0.09% | 1.29x | 0.0 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.12487 | 59.547 | 54.317 | +5.30% | +2.13% | 0.46x | 32.1 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.81367 | 50.928 | 57.728 | +0.40% | +0.14% | 0.25x | 0.1 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1571.55 | 50.367 | 59.966 | +0.71% | -0.06% | 0.07x | 0.1 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ANTS/USD | 0.5068 | 40.073 | 45.676 | +2.03% | +0.64% | 0.12x | 7.9 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4564 | 39.428 | 38.686 | +0.75% | +0.13% | 1.01x | 5.5 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BNB/USD | 464.8 | 34.569 | 36.051 | +0.30% | -0.18% | 0.94x | 2.6 | 2026-12-25T19:11:30.620492+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 82.367 | 0.71192 | -0.10% | 0.82x |
| 2 | XMR/USD | 79.454 | 399.23 | +0.26% | 1.25x |
| 3 | CAP/USD | 76.308 | 0.104388 | +1.25% | 0.28x |
| 4 | CC/USD | 68.512 | 0.08632 | -0.30% | 2.46x |
| 5 | NIGHT/USD | 66.535 | 0.03785 | +0.03% | 1.26x |
| 6 | ETH/USD | 59.966 | 1571.55 | -0.06% | 0.07x |
| 7 | XRP/USD | 57.728 | 0.81367 | +0.14% | 0.25x |
| 8 | XBT/USD | 57.496 | 49359.1 | -0.09% | 1.29x |
| 9 | USELESS/USD | 54.317 | 0.12487 | +2.13% | 0.46x |
| 10 | ANTS/USD | 45.676 | 0.5068 | +0.64% | 0.12x |
| 11 | PEARL/USD | 38.686 | 1.4564 | +0.13% | 1.01x |
| 12 | BNB/USD | 36.051 | 464.8 | -0.18% | 0.94x |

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

- Persisted scans: 5403; predictions: 52512; observations: 3262819.
- Matured sampled outcomes across 1/6/24/48h: 156651; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51833635069 · **Generation:** 5403 · **Legacy run:** 51833635069
**Main quote time:** 2026-12-25T19:11:39.159269+00:00 · **Legacy report time:** 2026-12-25T19:12:06.458951+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 399.23 | 83.28 | +0.26% | 1.25x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.08632 | 81.63 | -0.30% | 2.46x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.71192 | 80.09 | -0.10% | 0.82x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 4 | CAP/USD | 0.104388 | 75.32 | +1.25% | 0.28x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.03785 | 69.24 | +0.03% | 1.26x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 49359.1 | 60.00 | -0.09% | 1.29x | WEAK 40/100 | HIGH 61/100 | Watch |
| 7 | USELESS/USD | 0.12487 | 59.55 | +2.13% | 0.46x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 8 | XRP/USD | 0.81367 | 50.93 | +0.14% | 0.25x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1571.55 | 50.37 | -0.06% | 0.07x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ANTS/USD | 0.5068 | 40.07 | +0.64% | 0.12x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 11 | PEARL/USD | 1.4564 | 39.43 | +0.13% | 1.01x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 12 | BNB/USD | 464.8 | 34.57 | -0.18% | 0.94x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 399.61 | 86.79 | +0.26% | 1.25x | 10932 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
