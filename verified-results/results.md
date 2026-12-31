# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T20:36:39.683813+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53033544255
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4e51f4b2405e4bde3913dd6e56cd9ba0bb7077c3 (atomic ledger/results publication)
**Ledger generation:** 6084 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.93 | 95.305 | 99.295 | +7.19% | +0.25% | 0.47x | 1.4 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 1030.27 | 93.223 | 93.874 | +5.84% | -0.05% | 0.96x | 4.1 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003625 | 91.889 | 76.060 | +4.11% | +0.17% | 5.54x | 8.3 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZAMA/USD | 0.03815 | 79.837 | 72.076 | +5.47% | +0.31% | 1.62x | 2.6 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.10013 | 73.809 | 74.638 | +2.88% | +0.89% | 0.47x | 1.0 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | STRK/USD | 0.07549 | 60.879 | 64.480 | +2.58% | +0.49% | 0.39x | 17.2 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.72524 | 46.097 | 46.956 | +1.19% | -0.26% | 1.05x | 12.1 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | PAXG/USD | 3552.38 | 43.225 | 49.005 | +1.29% | -0.07% | 0.46x | 1.7 | 2026-12-31T20:36:33.669967+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.295 | 70.93 | +0.25% | 0.47x |
| 2 | ZEC/USD | 93.874 | 1030.27 | -0.05% | 0.96x |
| 3 | PUMP/USD | 76.060 | 0.003625 | +0.17% | 5.54x |
| 4 | CC/USD | 74.638 | 0.10013 | +0.89% | 0.47x |
| 5 | ZAMA/USD | 72.076 | 0.03815 | +0.31% | 1.62x |
| 6 | STRK/USD | 64.480 | 0.07549 | +0.49% | 0.39x |
| 7 | PAXG/USD | 49.005 | 3552.38 | -0.07% | 0.46x |
| 8 | DGAI/USD | 46.956 | 0.72524 | -0.26% | 1.05x |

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

- Persisted scans: 6084; predictions: 58986; observations: 3674366.
- Matured sampled outcomes across 1/6/24/48h: 182173; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1306 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53033544255 · **Generation:** 6084 · **Legacy run:** 53033544255
**Main quote time:** 2026-12-31T20:36:39.683813+00:00 · **Legacy report time:** 2026-12-31T20:37:25.642897+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.93 | 95.31 | +0.25% | 0.47x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 1030.27 | 93.22 | -0.05% | 0.96x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003625 | 91.89 | +0.17% | 5.54x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ZAMA/USD ⭐ | 0.03815 | 79.84 | +0.31% | 1.62x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 5 | CC/USD | 0.10013 | 73.81 | +0.89% | 0.47x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | STRK/USD | 0.07549 | 60.88 | +0.49% | 0.39x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 7 | DGAI/USD | 0.72524 | 46.10 | -0.26% | 1.05x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | PAXG/USD | 3552.38 | 43.22 | -0.07% | 0.46x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003625 | 91.37 | +0.17% | 5.54x | 8011 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZAMA/USD ⭐ | 0.03826 | 76.47 | +0.31% | 1.62x | 5469 | STRONG 93/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
