# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T18:51:22.154082+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47400935982
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0aca3befc873997c7146208bf2170f0317ada957 (atomic ledger/results publication)
**Ledger generation:** 3032 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02566 | 69.952 | 76.620 | +6.92% | -0.08% | 0.37x | 19.5 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PAXG/USD | 3737.97 | 64.922 | 54.553 | +0.79% | +0.13% | 1.97x | 1.6 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09425 | 62.364 | 53.900 | +0.30% | +0.02% | 1.84x | 6.4 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XAUT/USD | 3741.9 | 49.081 | 49.328 | +0.94% | +0.08% | 0.93x | 0.3 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1362 | 41.354 | 34.521 | +0.89% | -0.29% | 1.83x | 7.3 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ARB/USD | 0.1219 | 41.117 | 48.483 | +1.58% | -0.74% | 0.63x | 8.2 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.04601 | 25.902 | 33.123 | +0.66% | -0.35% | 0.45x | 8.7 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | MEGA/USD | 0.0378 | 22.485 | 32.408 | +2.63% | -0.97% | 0.49x | 34.4 | 2026-12-04T18:51:17.488371+00:00 | Not calibrated | WEAK 6/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 76.620 | 0.02566 | -0.08% | 0.37x |
| 2 | PAXG/USD | 54.553 | 3737.97 | +0.13% | 1.97x |
| 3 | ALGO/USD | 53.900 | 0.09425 | +0.02% | 1.84x |
| 4 | XAUT/USD | 49.328 | 3741.9 | +0.08% | 0.93x |
| 5 | ARB/USD | 48.483 | 0.1219 | -0.74% | 0.63x |
| 6 | WIF/USD | 34.521 | 0.1362 | -0.29% | 1.83x |
| 7 | XPL/USD | 33.123 | 0.04601 | -0.35% | 0.45x |
| 8 | MEGA/USD | 32.408 | 0.0378 | -0.97% | 0.49x |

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

- Persisted scans: 3032; predictions: 27599; observations: 1838962.
- Matured sampled outcomes across 1/6/24/48h: 76091; gap abstentions: 30330. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47400935982 · **Generation:** 3032 · **Legacy run:** 47400935982
**Main quote time:** 2026-12-04T18:51:22.154082+00:00 · **Legacy report time:** 2026-12-04T18:51:50.678742+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02566 | 69.95 | -0.08% | 0.37x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 2 | PAXG/USD ⭐ | 3737.97 | 64.92 | +0.13% | 1.97x | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09425 | 62.36 | +0.02% | 1.84x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 4 | XAUT/USD | 3741.9 | 49.08 | +0.08% | 0.93x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 5 | WIF/USD | 0.1362 | 41.35 | -0.29% | 1.83x | WEAK 41/100 | HIGH 66/100 | Watch |
| 6 | ARB/USD | 0.1219 | 41.12 | -0.74% | 0.63x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XPL/USD | 0.04601 | 25.90 | -0.35% | 0.45x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | MEGA/USD | 0.0378 | 22.49 | -0.97% | 0.49x | WEAK 6/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 2.8902 | 72.37 | +0.75% | 1.55x | 2142 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 2 | PAXG/USD ⭐ | 3736.54 | 59.22 | +0.13% | 1.97x | 5816 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
