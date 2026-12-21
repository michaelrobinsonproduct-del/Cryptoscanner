# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T07:57:31.334207+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50754514459
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a6e685f0ff0417a69be5ad0f22411ea7f03c4162 (atomic ledger/results publication)
**Ledger generation:** 4860 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.083 | 77.950 | 59.284 | +3.73% | +0.73% | 2.61x | 5.9 | 2026-12-21T07:57:27.205160+00:00 | Not calibrated | STRONG 94/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 170.4611 | 66.091 | 53.023 | +0.67% | +0.18% | 2.22x | 6.4 | 2026-12-21T07:57:27.205160+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DCR/USD | 7.508 | 46.038 | 29.500 | +0.87% | +0.31% | 6.58x | 14.7 | 2026-12-21T07:57:27.205160+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04529 | 39.834 | 39.118 | +1.59% | +0.31% | 0.92x | 6.6 | 2026-12-21T07:57:27.205160+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | UNI/USD | 4.471 | 39.001 | 47.494 | +1.43% | -0.20% | 0.25x | 4.0 | 2026-12-21T07:57:27.205160+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 3.8115 | 35.438 | 36.241 | +1.16% | -0.25% | 1.04x | 10.8 | 2026-12-21T07:57:27.205160+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 59.284 | 5.083 | +0.73% | 2.61x |
| 2 | TAO/USD | 53.023 | 170.4611 | +0.18% | 2.22x |
| 3 | UNI/USD | 47.494 | 4.471 | -0.20% | 0.25x |
| 4 | SKY/USD | 39.118 | 0.04529 | +0.31% | 0.92x |
| 5 | PIEVERSE/USD | 36.241 | 3.8115 | -0.25% | 1.04x |
| 6 | DCR/USD | 29.500 | 7.508 | +0.31% | 6.58x |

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

- Persisted scans: 4860; predictions: 47664; observations: 2936561.
- Matured sampled outcomes across 1/6/24/48h: 140707; gap abstentions: 46962. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50754514459 · **Generation:** 4860 · **Legacy run:** 50754514459
**Main quote time:** 2026-12-21T07:57:31.334207+00:00 · **Legacy report time:** 2026-12-21T07:58:03.824064+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.083 | 77.95 | +0.73% | 2.61x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 170.4611 | 66.09 | +0.18% | 2.22x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | DCR/USD ⭐ | 7.508 | 46.04 | +0.31% | 6.58x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 4 | SKY/USD | 0.04529 | 39.83 | +0.31% | 0.92x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 5 | UNI/USD | 4.471 | 39.00 | -0.20% | 0.25x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PIEVERSE/USD | 3.8115 | 35.44 | -0.25% | 1.04x | WEAK 23/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.085 | 79.60 | +0.73% | 2.61x | 3677 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 170.4611 | 62.86 | +0.18% | 2.22x | 7625 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | DCR/USD ⭐ | 7.542 | 44.18 | +0.31% | 6.58x | 2261 | STRONG 87/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** INJ/USD, TAO/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
