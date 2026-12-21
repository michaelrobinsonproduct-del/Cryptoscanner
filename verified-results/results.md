# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T12:17:39.604472+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50797404894
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8e48e00b0d0f4c12492e30f5cf87ef5ea6d1d1d8 (atomic ledger/results publication)
**Ledger generation:** 4881 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3404 | 67.401 | 64.103 | +9.14% | +1.47% | 0.59x | 23.5 | 2026-12-21T12:17:36.517409+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 94/100 | Do nothing | WATCH |
| 2 | SKY/USD | 0.04576 | 44.119 | 45.944 | +2.65% | -0.50% | 1.07x | 8.7 | 2026-12-21T12:17:36.517409+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 3 | DRIFT/USD | 0.006091 | 34.112 | 46.211 | +3.22% | -1.20% | 0.39x | 14.8 | 2026-12-21T12:17:36.517409+00:00 | Not calibrated | WEAK 17/100 | EXTREME 98/100 | Do nothing | WATCH |
| 4 | AUD/USD | 0.64822 | 33.621 | 40.184 | +0.28% | -0.01% | 0.35x | 0.8 | 2026-12-21T12:17:36.517409+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PROS/USD | 0.676 | 32.731 | 26.372 | +1.29% | -1.73% | 6.66x | 29.6 | 2026-12-21T12:17:36.517409+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 64.103 | 0.3404 | +1.47% | 0.59x |
| 2 | DRIFT/USD | 46.211 | 0.006091 | -1.20% | 0.39x |
| 3 | SKY/USD | 45.944 | 0.04576 | -0.50% | 1.07x |
| 4 | AUD/USD | 40.184 | 0.64822 | -0.01% | 0.35x |
| 5 | PROS/USD | 26.372 | 0.676 | -1.73% | 6.66x |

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

- Persisted scans: 4881; predictions: 47809; observations: 2949244.
- Matured sampled outcomes across 1/6/24/48h: 140935; gap abstentions: 47362. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50797404894 · **Generation:** 4881 · **Legacy run:** 50797404894
**Main quote time:** 2026-12-21T12:17:39.604472+00:00 · **Legacy report time:** 2026-12-21T12:18:17.440754+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD | 0.3404 | 67.40 | +1.47% | 0.59x | MODERATE 54/100 | EXTREME 94/100 | Do nothing |
| 2 | SKY/USD | 0.04576 | 44.12 | -0.50% | 1.07x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 3 | DRIFT/USD | 0.006091 | 34.11 | -1.20% | 0.39x | WEAK 17/100 | EXTREME 98/100 | Do nothing |
| 4 | AUD/USD | 0.64822 | 33.62 | -0.01% | 0.35x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PROS/USD | 0.676 | 32.73 | -1.73% | 6.66x | WEAK 36/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.09135 | 85.26 | +1.46% | 4.30x | 3383 | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 2 | PIEVERSE/USD | 3.7724 | 36.04 | +0.86% | 6.04x | 2809 | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
