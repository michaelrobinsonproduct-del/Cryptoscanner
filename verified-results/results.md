# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T13:38:16.591821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47117142283
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** e47494f4b561acb40df8aa9e580fe8bcaf6395df (atomic ledger/results publication)
**Ledger generation:** 2866 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2431 | 96.853 | 76.559 | +3.23% | +1.06% | 3.80x | 2.2 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PAXG/USD | 3750.48 | 75.293 | 77.827 | +3.34% | +0.06% | 0.72x | 1.1 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XAUT/USD | 3746.3 | 66.461 | 59.677 | +3.14% | +0.09% | 1.64x | 0.3 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CT/USD | 0.144 | 65.131 | 69.634 | +7.06% | +0.49% | 0.31x | 13.9 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | INJ/USD | 6.125 | 62.377 | 49.420 | +1.68% | -0.41% | 5.48x | 13.1 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XPL/USD | 0.04602 | 46.384 | 37.206 | +1.25% | +0.26% | 1.79x | 8.7 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SHX/USD | 0.003292 | 43.036 | 50.366 | +2.88% | -0.15% | 0.34x | 3.0 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | BAT/USD | 0.0723 | 39.039 | 42.318 | +2.08% | +0.03% | 0.66x | 8.3 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7794 | 38.593 | 38.414 | +0.49% | -0.81% | 1.42x | 7.7 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CLOUD/USD | 0.0561 | 37.877 | 58.035 | +7.68% | -3.07% | 0.52x | 35.7 | 2026-12-03T13:38:12.896358+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 77.827 | 3750.48 | +0.06% | 0.72x |
| 2 | NEAR/USD | 76.559 | 3.2431 | +1.06% | 3.80x |
| 3 | CT/USD | 69.634 | 0.144 | +0.49% | 0.31x |
| 4 | XAUT/USD | 59.677 | 3746.3 | +0.09% | 1.64x |
| 5 | CLOUD/USD | 58.035 | 0.0561 | -3.07% | 0.52x |
| 6 | SHX/USD | 50.366 | 0.003292 | -0.15% | 0.34x |
| 7 | INJ/USD | 49.420 | 6.125 | -0.41% | 5.48x |
| 8 | BAT/USD | 42.318 | 0.0723 | +0.03% | 0.66x |
| 9 | TRUMP/USD | 38.414 | 0.7794 | -0.81% | 1.42x |
| 10 | XPL/USD | 37.206 | 0.04602 | +0.26% | 1.79x |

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

- Persisted scans: 2866; predictions: 26097; observations: 1738347.
- Matured sampled outcomes across 1/6/24/48h: 72732; gap abstentions: 27291. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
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

**Writer:** 47117142283 · **Generation:** 2866 · **Legacy run:** 47117142283
**Main quote time:** 2026-12-03T13:38:16.591821+00:00 · **Legacy report time:** 2026-12-03T13:39:02.731192+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2431 | 96.85 | +1.06% | 3.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PAXG/USD | 3750.48 | 75.29 | +0.06% | 0.72x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 3 | XAUT/USD ⭐ | 3746.3 | 66.46 | +0.09% | 1.64x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | CT/USD | 0.144 | 65.13 | +0.49% | 0.31x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 5 | INJ/USD | 6.125 | 62.38 | -0.41% | 5.48x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 6 | XPL/USD ⭐ | 0.04602 | 46.38 | +0.26% | 1.79x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 7 | SHX/USD | 0.003292 | 43.04 | -0.15% | 0.34x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | BAT/USD | 0.0723 | 39.04 | +0.03% | 0.66x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |
| 9 | TRUMP/USD | 0.7794 | 38.59 | -0.81% | 1.42x | WEAK 39/100 | HIGH 61/100 | Watch |
| 10 | CLOUD/USD | 0.0561 | 37.88 | -3.07% | 0.52x | WEAK 9/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2536 | 94.93 | +1.06% | 3.80x | 40775 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3746.3 | 80.61 | +0.09% | 1.64x | 3625 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XPL/USD ⭐ | 0.04621 | 49.68 | +0.26% | 1.79x | 4141 | STRONG 80/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, XAUT/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
