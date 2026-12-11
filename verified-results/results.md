# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T01:45:13.656981+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48691930849
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f4038b063944e651b75a2d9ca350a93d1913d3cd (atomic ledger/results publication)
**Ledger generation:** 3743 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09954 | 90.258 | 69.067 | +3.09% | +1.80% | 2.22x | 15.1 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | APE/USD | 0.05246 | 73.623 | 51.273 | +2.92% | +1.47% | 3.75x | 3.8 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 348.71 | 63.989 | 56.970 | +1.53% | +0.36% | 1.52x | 7.2 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 36.54 | 62.160 | 63.538 | +1.42% | +0.74% | 0.49x | 2.7 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SAPIEN/USD | 0.03373 | 60.495 | 46.856 | +2.52% | +1.57% | 1.58x | 3.0 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XBT/USD | 47147.7 | 54.914 | 59.032 | +0.58% | +0.09% | 0.54x | 0.0 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 58.31 | 52.282 | 58.491 | +0.62% | -0.12% | 0.44x | 1.7 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1453.14 | 51.358 | 57.334 | +0.34% | -0.07% | 0.44x | 0.1 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | AAVE/USD | 90.48 | 50.709 | 44.262 | +0.31% | -0.17% | 1.73x | 6.6 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XLM/USD | 0.117886 | 48.242 | 51.016 | +0.51% | +0.23% | 0.61x | 4.0 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.6365 | 48.138 | 57.510 | +0.68% | -0.15% | 0.14x | 4.6 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5772 | 47.449 | 56.271 | +1.23% | +0.10% | 0.07x | 3.5 | 2026-12-11T01:45:05.039192+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.067 | 0.09954 | +1.80% | 2.22x |
| 2 | LTC/USD | 63.538 | 36.54 | +0.74% | 0.49x |
| 3 | XBT/USD | 59.032 | 47147.7 | +0.09% | 0.54x |
| 4 | SOL/USD | 58.491 | 58.31 | -0.12% | 0.44x |
| 5 | NEAR/USD | 57.510 | 2.6365 | -0.15% | 0.14x |
| 6 | ETH/USD | 57.334 | 1453.14 | -0.07% | 0.44x |
| 7 | XMR/USD | 56.970 | 348.71 | +0.36% | 1.52x |
| 8 | SUI/USD | 56.271 | 0.5772 | +0.10% | 0.07x |
| 9 | APE/USD | 51.273 | 0.05246 | +1.47% | 3.75x |
| 10 | XLM/USD | 51.016 | 0.117886 | +0.23% | 0.61x |
| 11 | SAPIEN/USD | 46.856 | 0.03373 | +1.57% | 1.58x |
| 12 | AAVE/USD | 44.262 | 90.48 | -0.17% | 1.73x |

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

- Persisted scans: 3743; predictions: 35178; observations: 2266196.
- Matured sampled outcomes across 1/6/24/48h: 100043; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 656 (sampled only; not a success-rate estimate).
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

**Writer:** 48691930849 · **Generation:** 3743 · **Legacy run:** 48691930849
**Main quote time:** 2026-12-11T01:45:13.656981+00:00 · **Legacy report time:** 2026-12-11T01:45:50.080650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09954 | 90.26 | +1.80% | 2.22x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | APE/USD ⭐ | 0.05246 | 73.62 | +1.47% | 3.75x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 348.71 | 63.99 | +0.36% | 1.52x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 36.54 | 62.16 | +0.74% | 0.49x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | SAPIEN/USD ⭐ | 0.03373 | 60.50 | +1.57% | 1.58x | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 6 | XBT/USD | 47147.7 | 54.91 | +0.09% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 58.31 | 52.28 | -0.12% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1453.14 | 51.36 | -0.07% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | AAVE/USD | 90.48 | 50.71 | -0.17% | 1.73x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | XLM/USD | 0.117886 | 48.24 | +0.23% | 0.61x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.6365 | 48.14 | -0.15% | 0.14x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.5772 | 47.45 | +0.10% | 0.07x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09959 | 84.93 | +1.80% | 2.22x | 13821 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | APE/USD ⭐ | 0.05246 | 71.12 | +1.47% | 3.75x | 6688 | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 3 | SAPIEN/USD ⭐ | 0.03368 | 57.88 | +1.57% | 1.58x | 4167 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 4 | XMR/USD ⭐ | 348.68 | 55.30 | +0.36% | 1.52x | 7526 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, APE/USD, XMR/USD, SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
