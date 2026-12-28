# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T22:12:30.541332+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52395286915
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1dede79e2576cc1698a28dbb85c105dc8f6ba969 (atomic ledger/results publication)
**Ledger generation:** 5717 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04016 | 71.270 | 58.954 | +2.50% | +0.27% | 2.09x | 2.5 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003473 | 62.126 | 68.608 | +3.80% | -0.43% | 0.57x | 11.5 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00919 | 61.922 | 66.304 | +4.67% | -0.11% | 0.62x | 10.9 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10542 | 54.260 | 59.613 | +3.14% | +0.07% | 0.43x | 7.6 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZEC/USD | 803.75 | 51.991 | 60.080 | +1.09% | +0.08% | 0.15x | 5.1 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7571 | 48.075 | 52.239 | +3.44% | -0.32% | 0.74x | 9.3 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | JTO/USD | 0.16581 | 39.472 | 42.739 | +2.51% | +0.45% | 0.45x | 11.5 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.71901 | 37.163 | 38.785 | +0.86% | -0.18% | 0.93x | 21.6 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | LAPTOP/USD | 0.01047 | 35.544 | 43.205 | +3.15% | -1.60% | 1.03x | 19.1 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 23/100 | EXTREME 90/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.3555 | 31.621 | 41.608 | +0.85% | -0.65% | 0.33x | 0.7 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.04451 | 27.760 | 37.255 | +1.04% | -0.04% | 0.07x | 6.7 | 2026-12-28T22:12:25.845492+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 68.608 | 0.003473 | -0.43% | 0.57x |
| 2 | MON/USD | 66.304 | 0.00919 | -0.11% | 0.62x |
| 3 | ZEC/USD | 60.080 | 803.75 | +0.08% | 0.15x |
| 4 | ALGO/USD | 59.613 | 0.10542 | +0.07% | 0.43x |
| 5 | NIGHT/USD | 58.954 | 0.04016 | +0.27% | 2.09x |
| 6 | TRUMP/USD | 52.239 | 0.7571 | -0.32% | 0.74x |
| 7 | LAPTOP/USD | 43.205 | 0.01047 | -1.60% | 1.03x |
| 8 | JTO/USD | 42.739 | 0.16581 | +0.45% | 0.45x |
| 9 | PEARL/USD | 41.608 | 1.3555 | -0.65% | 0.33x |
| 10 | DGAI/USD | 38.785 | 0.71901 | -0.18% | 0.93x |
| 11 | SKY/USD | 37.255 | 0.04451 | -0.04% | 0.07x |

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

- Persisted scans: 5717; predictions: 54778; observations: 3452413.
- Matured sampled outcomes across 1/6/24/48h: 167240; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52395286915 · **Generation:** 5717 · **Legacy run:** 52395286915
**Main quote time:** 2026-12-28T22:12:30.541332+00:00 · **Legacy report time:** 2026-12-28T22:13:07.047917+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04016 | 71.27 | +0.27% | 2.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.003473 | 62.13 | -0.43% | 0.57x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | MON/USD | 0.00919 | 61.92 | -0.11% | 0.62x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | ALGO/USD | 0.10542 | 54.26 | +0.07% | 0.43x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZEC/USD | 803.75 | 51.99 | +0.08% | 0.15x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRUMP/USD | 0.7571 | 48.07 | -0.32% | 0.74x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | JTO/USD | 0.16581 | 39.47 | +0.45% | 0.45x | MODERATE 45/100 | EXTREME 88/100 | Do nothing |
| 8 | DGAI/USD | 0.71901 | 37.16 | -0.18% | 0.93x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | LAPTOP/USD | 0.01047 | 35.54 | -1.60% | 1.03x | WEAK 23/100 | EXTREME 90/100 | Do nothing |
| 10 | PEARL/USD | 1.3555 | 31.62 | -0.65% | 0.33x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | SKY/USD | 0.04451 | 27.76 | -0.04% | 0.07x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04011 | 73.30 | +0.27% | 2.09x | 28368 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
