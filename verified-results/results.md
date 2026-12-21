# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T06:32:13.332832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50743330375
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f76edf70c2369c5c373bcc54042c237a122da13d (atomic ledger/results publication)
**Ledger generation:** 4854 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.8 | 59.120 | 53.295 | +0.87% | +0.26% | 1.45x | 9.5 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04513 | 50.617 | 36.576 | +1.23% | +0.24% | 2.28x | 6.6 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 3 | GEN/USD | 0.02639 | 50.604 | 40.651 | +3.82% | -1.01% | 8.59x | 37.9 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | INJ/USD | 5.021 | 48.137 | 50.106 | +2.47% | +0.50% | 0.55x | 6.0 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.8228 | 43.270 | 36.838 | +1.46% | +1.12% | 1.09x | 13.6 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | UNI/USD | 4.4581 | 40.482 | 44.653 | +1.14% | +0.28% | 0.44x | 5.4 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DCR/USD | 7.477 | 32.518 | 29.221 | +0.46% | +0.11% | 1.28x | 9.4 | 2026-12-21T06:32:07.454945+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 53.295 | 170.8 | +0.26% | 1.45x |
| 2 | INJ/USD | 50.106 | 5.021 | +0.50% | 0.55x |
| 3 | UNI/USD | 44.653 | 4.4581 | +0.28% | 0.44x |
| 4 | GEN/USD | 40.651 | 0.02639 | -1.01% | 8.59x |
| 5 | PIEVERSE/USD | 36.838 | 3.8228 | +1.12% | 1.09x |
| 6 | SKY/USD | 36.576 | 0.04513 | +0.24% | 2.28x |
| 7 | DCR/USD | 29.221 | 7.477 | +0.11% | 1.28x |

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

- Persisted scans: 4854; predictions: 47627; observations: 2932937.
- Matured sampled outcomes across 1/6/24/48h: 140661; gap abstentions: 46857. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50743330375 · **Generation:** 4854 · **Legacy run:** 50743330375
**Main quote time:** 2026-12-21T06:32:13.332832+00:00 · **Legacy report time:** 2026-12-21T06:32:50.058194+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 170.8 | 59.12 | +0.26% | 1.45x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04513 | 50.62 | +0.24% | 2.28x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | GEN/USD | 0.02639 | 50.60 | -1.01% | 8.59x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 4 | INJ/USD | 5.021 | 48.14 | +0.50% | 0.55x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 3.8228 | 43.27 | +1.12% | 1.09x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 6 | UNI/USD | 4.4581 | 40.48 | +0.28% | 0.44x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | DCR/USD | 7.477 | 32.52 | +0.11% | 1.28x | WEAK 41/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5868 | 52.16 | +0.26% | 1.66x | 5825 | STRONG 71/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD | 7.87935 | 50.56 | +0.23% | 3.58x | 5964 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 170.8 | 48.21 | +0.26% | 1.45x | 7691 | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 3.8228 | 45.29 | +1.12% | 1.09x | 3098 | MODERATE 68/100 | HIGH 67/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04522 | 41.13 | +0.24% | 2.28x | 2074 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TAO/USD, SKY/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
