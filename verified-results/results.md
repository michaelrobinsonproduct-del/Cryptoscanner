# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T04:53:49.409517+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48231374977
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** daa1694933cfea5b7013ec2f21b12d3b313233d4 (atomic ledger/results publication)
**Ledger generation:** 3499 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04311 | 74.711 | 72.357 | +7.05% | -0.32% | 1.40x | 11.6 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | XBT/USD | 47492.9 | 57.242 | 57.936 | +0.42% | +0.33% | 0.77x | 0.0 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.713e-06 | 44.504 | 47.474 | +0.38% | +0.90% | 0.25x | 2.7 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AZTEC/USD | 0.0087 | 42.862 | 35.561 | +1.73% | +0.56% | 1.45x | 14.9 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XAUT/USD | 3760.2 | 38.569 | 37.179 | +0.79% | -0.04% | 1.16x | 0.3 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | PAXG/USD | 3758.91 | 32.794 | 41.885 | +0.80% | -0.02% | 0.10x | 1.3 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.084083 | 23.911 | 33.746 | +0.84% | -0.90% | 0.47x | 6.2 | 2026-12-09T04:53:42.891263+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 72.357 | 0.04311 | -0.32% | 1.40x |
| 2 | XBT/USD | 57.936 | 47492.9 | +0.33% | 0.77x |
| 3 | PEPE/USD | 47.474 | 3.713e-06 | +0.90% | 0.25x |
| 4 | PAXG/USD | 41.885 | 3758.91 | -0.02% | 0.10x |
| 5 | XAUT/USD | 37.179 | 3760.2 | -0.04% | 1.16x |
| 6 | AZTEC/USD | 35.561 | 0.0087 | +0.56% | 1.45x |
| 7 | CAP/USD | 33.746 | 0.084083 | -0.90% | 0.47x |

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

- Persisted scans: 3499; predictions: 32791; observations: 2121091.
- Matured sampled outcomes across 1/6/24/48h: 92713; gap abstentions: 35449. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48231374977 · **Generation:** 3499 · **Legacy run:** 48231374977
**Main quote time:** 2026-12-09T04:53:49.409517+00:00 · **Legacy report time:** 2026-12-09T04:54:13.753175+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04311 | 74.71 | -0.32% | 1.40x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 2 | XBT/USD | 47492.9 | 57.24 | +0.33% | 0.77x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD | 3.713e-06 | 44.50 | +0.90% | 0.25x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 4 | AZTEC/USD ⭐ | 0.0087 | 42.86 | +0.56% | 1.45x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 5 | XAUT/USD | 3760.2 | 38.57 | -0.04% | 1.16x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | PAXG/USD | 3758.91 | 32.79 | -0.02% | 0.10x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CAP/USD | 0.084083 | 23.91 | -0.90% | 0.47x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AZTEC/USD ⭐ | 0.00871 | 48.21 | +0.56% | 1.45x | 2872 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** AZTEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
