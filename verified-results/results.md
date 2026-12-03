# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T13:48:47.089497+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47118900268
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 0d9be9040a6376811520f92b119b4fe3c5dd0c93 (atomic ledger/results publication)
**Ledger generation:** 2867 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3498 | 105.510 | 94.624 | +6.63% | +3.01% | 0.59x | 10.8 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | STRONG 75/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | PAXG/USD | 3732.89 | 66.788 | 74.513 | +2.85% | -0.18% | 0.32x | 0.9 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7931 | 66.769 | 50.407 | +2.26% | +2.02% | 1.63x | 8.8 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SHX/USD | 0.003309 | 60.802 | 52.601 | +3.41% | +0.03% | 1.80x | 6.0 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | MODERATE 65/100 | HIGH 60/100 | Watch | WATCH |
| 5 | INJ/USD | 6.222 | 60.329 | 58.654 | +3.29% | +1.39% | 0.47x | 17.7 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XAUT/USD | 3729.8 | 56.091 | 56.338 | +2.69% | -0.19% | 1.07x | 0.5 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XTEN/USD | 0.1302 | 54.120 | 21.277 | +0.93% | +3.57% | 48.80x | 38.4 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | CT/USD | 0.1443 | 52.430 | 62.721 | +7.29% | -0.42% | 0.18x | 27.7 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | BAT/USD | 0.07299 | 46.248 | 41.743 | +3.05% | +1.40% | 0.75x | 23.2 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | WEAK 43/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.04649 | 43.012 | 45.594 | +2.29% | +0.89% | 0.30x | 6.5 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | OP/USD | 0.0724 | 29.100 | 26.665 | +1.02% | +1.63% | 0.43x | 26.3 | 2026-12-03T13:48:43.509792+00:00 | Not calibrated | WEAK 35/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 94.624 | 3.3498 | +3.01% | 0.59x |
| 2 | PAXG/USD | 74.513 | 3732.89 | -0.18% | 0.32x |
| 3 | CT/USD | 62.721 | 0.1443 | -0.42% | 0.18x |
| 4 | INJ/USD | 58.654 | 6.222 | +1.39% | 0.47x |
| 5 | XAUT/USD | 56.338 | 3729.8 | -0.19% | 1.07x |
| 6 | SHX/USD | 52.601 | 0.003309 | +0.03% | 1.80x |
| 7 | TRUMP/USD | 50.407 | 0.7931 | +2.02% | 1.63x |
| 8 | XPL/USD | 45.594 | 0.04649 | +0.89% | 0.30x |
| 9 | BAT/USD | 41.743 | 0.07299 | +1.40% | 0.75x |
| 10 | OP/USD | 26.665 | 0.0724 | +1.63% | 0.43x |
| 11 | XTEN/USD | 21.277 | 0.1302 | +3.57% | 48.80x |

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

- Persisted scans: 2867; predictions: 26108; observations: 1738957.
- Matured sampled outcomes across 1/6/24/48h: 72746; gap abstentions: 27327. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 391 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47118900268 · **Generation:** 2867 · **Legacy run:** 47118900268
**Main quote time:** 2026-12-03T13:48:47.089497+00:00 · **Legacy report time:** 2026-12-03T13:49:47.640332+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3498 | 105.51 | +3.01% | 0.59x | STRONG 75/100 | EXTREME 86/100 | Do nothing |
| 2 | PAXG/USD | 3732.89 | 66.79 | -0.18% | 0.32x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.7931 | 66.77 | +2.02% | 1.63x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | SHX/USD | 0.003309 | 60.80 | +0.03% | 1.80x | MODERATE 65/100 | HIGH 60/100 | Watch |
| 5 | INJ/USD | 6.222 | 60.33 | +1.39% | 0.47x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 6 | XAUT/USD | 3729.8 | 56.09 | -0.19% | 1.07x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | XTEN/USD ⭐ | 0.1302 | 54.12 | +3.57% | 48.80x | STRONG 77/100 | VERY_HIGH 82/100 | Watch |
| 8 | CT/USD | 0.1443 | 52.43 | -0.42% | 0.18x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 9 | BAT/USD | 0.07299 | 46.25 | +1.40% | 0.75x | WEAK 43/100 | EXTREME 87/100 | Do nothing |
| 10 | XPL/USD | 0.04649 | 43.01 | +0.89% | 0.30x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 11 | OP/USD | 0.0724 | 29.10 | +1.63% | 0.43x | WEAK 35/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7902 | 58.56 | +2.02% | 1.63x | 6931 | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 2 | XTEN/USD ⭐ | 0.13 | 46.20 | +3.57% | 48.80x | 2224 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** TRUMP/USD, XTEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
