# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T19:05:08.920344+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47403545389
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e32f137f3607da7fe5aec3687cc076656a894a89 (atomic ledger/results publication)
**Ledger generation:** 3033 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PAXG/USD | 3743.96 | 71.836 | 56.060 | +0.95% | +0.16% | 2.90x | 1.1 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02564 | 69.441 | 76.545 | +6.83% | +0.08% | 0.25x | 19.5 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XAUT/USD | 3746.7 | 66.296 | 50.507 | +1.07% | +0.16% | 2.76x | 0.3 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 946.32 | 59.273 | 49.324 | +0.32% | +0.98% | 1.50x | 15.8 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1226 | 54.697 | 52.799 | +2.17% | +0.91% | 0.74x | 8.2 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MEGA/USD | 0.03767 | 22.845 | 33.885 | +2.28% | -0.55% | 0.17x | 26.5 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | WEAK 6/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1359 | 20.896 | 29.301 | +0.67% | -0.29% | 0.31x | 14.7 | 2026-12-04T19:05:05.422978+00:00 | Not calibrated | WEAK 10/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 76.545 | 0.02564 | +0.08% | 0.25x |
| 2 | PAXG/USD | 56.060 | 3743.96 | +0.16% | 2.90x |
| 3 | ARB/USD | 52.799 | 0.1226 | +0.91% | 0.74x |
| 4 | XAUT/USD | 50.507 | 3746.7 | +0.16% | 2.76x |
| 5 | ZEC/USD | 49.324 | 946.32 | +0.98% | 1.50x |
| 6 | MEGA/USD | 33.885 | 0.03767 | -0.55% | 0.17x |
| 7 | WIF/USD | 29.301 | 0.1359 | -0.29% | 0.31x |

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

- Persisted scans: 3033; predictions: 27606; observations: 1839563.
- Matured sampled outcomes across 1/6/24/48h: 76115; gap abstentions: 30354. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47403545389 · **Generation:** 3033 · **Legacy run:** 47403545389
**Main quote time:** 2026-12-04T19:05:08.920344+00:00 · **Legacy report time:** 2026-12-04T19:05:39.593994+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3743.96 | 71.84 | +0.16% | 2.90x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | XDC/USD | 0.02564 | 69.44 | +0.08% | 0.25x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | XAUT/USD ⭐ | 3746.7 | 66.30 | +0.16% | 2.76x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 946.32 | 59.27 | +0.98% | 1.50x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | ARB/USD | 0.1226 | 54.70 | +0.91% | 0.74x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | MEGA/USD | 0.03767 | 22.84 | -0.55% | 0.17x | WEAK 6/100 | EXTREME 100/100 | Do nothing |
| 7 | WIF/USD | 0.1359 | 20.90 | -0.29% | 0.31x | WEAK 10/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3743.21 | 64.82 | +0.16% | 2.90x | 5924 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XAUT/USD ⭐ | 3746.7 | 64.70 | +0.16% | 2.76x | 4454 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | MORPHO/USD | 1.61839 | 37.88 | +0.82% | 5.56x | 3086 | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PAXG/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
