# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T07:03:45.855208+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47054295569
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 6532395a4dcc966238da49e34ffc4f09bc7913db (atomic ledger/results publication)
**Ledger generation:** 2827 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.08212 | 70.351 | 55.718 | +3.40% | +1.05% | 1.94x | 8.5 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.7916 | 54.114 | 43.647 | +2.06% | +0.90% | 1.59x | 19.0 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4892 | 46.804 | 46.151 | +1.76% | +0.82% | 0.65x | 5.4 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | CT/USD | 0.1394 | 45.658 | 53.007 | +3.64% | -0.57% | 0.55x | 7.2 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.02521 | 45.145 | 35.064 | +1.16% | -0.98% | 4.03x | 11.9 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XAUT/USD | 3669.1 | 42.396 | 39.383 | +1.02% | +0.04% | 1.28x | 0.5 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | MODERATE 46/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PAXG/USD | 3669.69 | 41.760 | 45.066 | +1.11% | -0.00% | 0.67x | 0.8 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SPACE/USD | 0.006729 | 40.957 | 33.229 | +0.84% | +1.45% | 1.05x | 8.9 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.09846 | 40.132 | 35.398 | +1.64% | -0.66% | 1.80x | 29.6 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.04567 | 26.853 | 31.386 | +0.48% | +0.31% | 0.39x | 6.6 | 2026-12-03T07:03:42.905536+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 55.718 | 0.08212 | +1.05% | 1.94x |
| 2 | CT/USD | 53.007 | 0.1394 | -0.57% | 0.55x |
| 3 | PEARL/USD | 46.151 | 1.4892 | +0.82% | 0.65x |
| 4 | PAXG/USD | 45.066 | 3669.69 | -0.00% | 0.67x |
| 5 | TRUMP/USD | 43.647 | 0.7916 | +0.90% | 1.59x |
| 6 | XAUT/USD | 39.383 | 3669.1 | +0.04% | 1.28x |
| 7 | USELESS/USD | 35.398 | 0.09846 | -0.66% | 1.80x |
| 8 | STRK/USD | 35.064 | 0.02521 | -0.98% | 4.03x |
| 9 | SPACE/USD | 33.229 | 0.006729 | +1.45% | 1.05x |
| 10 | XPL/USD | 31.386 | 0.04567 | +0.31% | 0.39x |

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

- Persisted scans: 2827; predictions: 25929; observations: 1714559.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26031. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47054295569 · **Generation:** 2827 · **Legacy run:** 47054295569
**Main quote time:** 2026-12-03T07:03:45.855208+00:00 · **Legacy report time:** 2026-12-03T07:04:27.743958+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08212 | 70.35 | +1.05% | 1.94x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.7916 | 54.11 | +0.90% | 1.59x | STRONG 77/100 | HIGH 61/100 | Consider small entry |
| 3 | PEARL/USD | 1.4892 | 46.80 | +0.82% | 0.65x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 4 | CT/USD | 0.1394 | 45.66 | -0.57% | 0.55x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 5 | STRK/USD | 0.02521 | 45.14 | -0.98% | 4.03x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 6 | XAUT/USD | 3669.1 | 42.40 | +0.04% | 1.28x | MODERATE 46/100 | HIGH 60/100 | Watch |
| 7 | PAXG/USD | 3669.69 | 41.76 | -0.00% | 0.67x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SPACE/USD ⭐ | 0.006729 | 40.96 | +1.45% | 1.05x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 9 | USELESS/USD | 0.09846 | 40.13 | -0.66% | 1.80x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | XPL/USD | 0.04567 | 26.85 | +0.31% | 0.39x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08223 | 75.25 | +1.05% | 1.94x | 4455 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.7888 | 52.73 | +0.90% | 1.59x | 6736 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 3 | SPACE/USD ⭐ | 0.006729 | 37.84 | +1.45% | 1.05x | 6581 | MODERATE 64/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, TRUMP/USD, SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
