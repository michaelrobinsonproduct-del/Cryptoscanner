# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T06:21:47.119012+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50741990086
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fd6553b9ce156cf17867b5f217868f57422f98d1 (atomic ledger/results publication)
**Ledger generation:** 4853 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.0177 | 55.654 | 50.648 | +0.41% | +0.09% | 1.45x | 8.0 | 2026-12-21T06:21:41.328492+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8293 | 46.228 | 33.127 | +1.63% | +1.06% | 1.78x | 23.5 | 2026-12-21T06:21:41.328492+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04503 | 46.168 | 34.979 | +1.01% | -0.40% | 2.32x | 6.7 | 2026-12-21T06:21:41.328492+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | INJ/USD | 4.992 | 38.836 | 44.898 | +1.88% | -0.24% | 0.51x | 8.0 | 2026-12-21T06:21:41.328492+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | UNI/USD | 4.4481 | 35.037 | 42.244 | +0.91% | +0.40% | 0.08x | 6.8 | 2026-12-21T06:21:41.328492+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DCR/USD | 7.48 | 27.382 | 27.494 | +0.50% | -0.19% | 1.08x | 13.4 | 2026-12-21T06:21:41.328492+00:00 | Not calibrated | WEAK 19/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 50.648 | 170.0177 | +0.09% | 1.45x |
| 2 | INJ/USD | 44.898 | 4.992 | -0.24% | 0.51x |
| 3 | UNI/USD | 42.244 | 4.4481 | +0.40% | 0.08x |
| 4 | SKY/USD | 34.979 | 0.04503 | -0.40% | 2.32x |
| 5 | PIEVERSE/USD | 33.127 | 3.8293 | +1.06% | 1.78x |
| 6 | DCR/USD | 27.494 | 7.48 | -0.19% | 1.08x |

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

- Persisted scans: 4853; predictions: 47620; observations: 2932333.
- Matured sampled outcomes across 1/6/24/48h: 140654; gap abstentions: 46837. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50741990086 · **Generation:** 4853 · **Legacy run:** 50741990086
**Main quote time:** 2026-12-21T06:21:47.119012+00:00 · **Legacy report time:** 2026-12-21T06:22:17.166892+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 170.0177 | 55.65 | +0.09% | 1.45x | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8293 | 46.23 | +1.06% | 1.78x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 3 | SKY/USD | 0.04503 | 46.17 | -0.40% | 2.32x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 4 | INJ/USD | 4.992 | 38.84 | -0.24% | 0.51x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | UNI/USD | 4.4481 | 35.04 | +0.40% | 0.08x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 6 | DCR/USD | 7.48 | 27.38 | -0.19% | 1.08x | WEAK 19/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8313 | 50.62 | +1.06% | 1.78x | 3106 | STRONG 80/100 | HIGH 60/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 170.0177 | 42.24 | +0.09% | 1.45x | 7650 | MODERATE 66/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
