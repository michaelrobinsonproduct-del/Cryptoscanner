# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T15:51:59.643010+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52329934274
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 01dc2bc7b12653850d28a1899c15b518635a8553 (atomic ledger/results publication)
**Ledger generation:** 5685 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.899 | 98.035 | 84.715 | +5.32% | -0.34% | 7.99x | 11.8 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.4537 | 84.272 | 68.930 | +9.22% | +0.07% | 4.45x | 17.9 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71847 | 43.104 | 41.072 | +0.78% | +0.18% | 1.11x | 15.3 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | JTO/USD | 0.16565 | 40.234 | 44.292 | +2.41% | -0.05% | 0.62x | 6.6 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10376 | 40.073 | 47.861 | +1.52% | -0.60% | 0.52x | 9.7 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.0003714 | 38.124 | 49.887 | +5.03% | -1.59% | 0.62x | 33.5 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00901 | 34.476 | 42.391 | +2.62% | -0.77% | 0.59x | 22.3 | 2026-12-28T15:51:55.206992+00:00 | Not calibrated | WEAK 12/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.715 | 33.899 | -0.34% | 7.99x |
| 2 | RIVER/USD | 68.930 | 1.4537 | +0.07% | 4.45x |
| 3 | AKE/USD | 49.887 | 0.0003714 | -1.59% | 0.62x |
| 4 | ALGO/USD | 47.861 | 0.10376 | -0.60% | 0.52x |
| 5 | JTO/USD | 44.292 | 0.16565 | -0.05% | 0.62x |
| 6 | MON/USD | 42.391 | 0.00901 | -0.77% | 0.59x |
| 7 | DGAI/USD | 41.072 | 0.71847 | +0.18% | 1.11x |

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

- Persisted scans: 5685; predictions: 54548; observations: 3433060.
- Matured sampled outcomes across 1/6/24/48h: 166419; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52329934274 · **Generation:** 5685 · **Legacy run:** 52329934274
**Main quote time:** 2026-12-28T15:51:59.643010+00:00 · **Legacy report time:** 2026-12-28T15:52:23.787196+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.899 | 98.04 | -0.34% | 7.99x | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.4537 | 84.27 | +0.07% | 4.45x | STRONG 92/100 | HIGH 66/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71847 | 43.10 | +0.18% | 1.11x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | JTO/USD | 0.16565 | 40.23 | -0.05% | 0.62x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 5 | ALGO/USD | 0.10376 | 40.07 | -0.60% | 0.52x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | AKE/USD | 0.0003714 | 38.12 | -1.59% | 0.62x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 7 | MON/USD | 0.00901 | 34.48 | -0.77% | 0.59x | WEAK 12/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4537 | 79.93 | +0.07% | 4.45x | 3407 | STRONG 90/100 | HIGH 66/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.71827 | 39.97 | +0.18% | 1.11x | 42203 | MODERATE 50/100 | HIGH 68/100 | Watch |

**Same-run overlap:** RIVER/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
