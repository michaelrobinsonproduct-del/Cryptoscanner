# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T06:04:33.896298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49730925927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99ac642eaef44293c5be111e944082cd0058633a (atomic ledger/results publication)
**Ledger generation:** 4345 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 360.51 | 88.633 | 73.977 | +3.21% | +0.55% | 2.19x | 6.9 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 152.0251 | 81.552 | 88.607 | +5.27% | +0.14% | 0.23x | 6.6 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LTC/USD | 42.47 | 75.667 | 85.883 | +4.58% | -0.63% | 0.29x | 2.4 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1512 | 74.249 | 69.903 | +10.12% | -0.92% | 1.90x | 13.2 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.821 | 64.348 | 67.017 | +8.31% | +0.31% | 0.58x | 22.0 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1404.5 | 59.397 | 67.826 | +1.84% | -0.33% | 0.32x | 0.1 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 55.65 | 59.369 | 64.700 | +1.51% | -0.29% | 0.61x | 1.8 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 63.16 | 57.723 | 66.960 | +1.82% | -0.16% | 0.16x | 1.6 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 627.54 | 57.456 | 64.885 | +1.71% | -0.09% | 0.30x | 4.1 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XBT/USD | 44737.6 | 56.863 | 62.883 | +1.13% | -0.43% | 0.61x | 0.0 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 433.89 | 51.923 | 57.971 | +0.88% | -0.17% | 0.48x | 1.2 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.00841 | 50.775 | 57.717 | +1.24% | -0.16% | 0.38x | 3.2 | 2026-12-16T06:04:27.562719+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 88.607 | 152.0251 | +0.14% | 0.23x |
| 2 | LTC/USD | 85.883 | 42.47 | -0.63% | 0.29x |
| 3 | XMR/USD | 73.977 | 360.51 | +0.55% | 2.19x |
| 4 | PONS/USD | 69.903 | 0.1512 | -0.92% | 1.90x |
| 5 | ETH/USD | 67.826 | 1404.5 | -0.33% | 0.32x |
| 6 | TRUMP/USD | 67.017 | 0.821 | +0.31% | 0.58x |
| 7 | HYPE/USD | 66.960 | 63.16 | -0.16% | 0.16x |
| 8 | ZEC/USD | 64.885 | 627.54 | -0.09% | 0.30x |
| 9 | SOL/USD | 64.700 | 55.65 | -0.29% | 0.61x |
| 10 | XBT/USD | 62.883 | 44737.6 | -0.43% | 0.61x |
| 11 | BNB/USD | 57.971 | 433.89 | -0.17% | 0.48x |
| 12 | LINK/USD | 57.717 | 7.00841 | -0.16% | 0.38x |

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

- Persisted scans: 4345; predictions: 42034; observations: 2627066.
- Matured sampled outcomes across 1/6/24/48h: 123767; gap abstentions: 39253. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49730925927 · **Generation:** 4345 · **Legacy run:** 49730925927
**Main quote time:** 2026-12-16T06:04:33.896298+00:00 · **Legacy report time:** 2026-12-16T06:05:09.391167+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 360.51 | 88.63 | +0.55% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 152.0251 | 81.55 | +0.14% | 0.23x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 3 | LTC/USD | 42.47 | 75.67 | -0.63% | 0.29x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | PONS/USD | 0.1512 | 74.25 | -0.92% | 1.90x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 5 | TRUMP/USD | 0.821 | 64.35 | +0.31% | 0.58x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 6 | ETH/USD | 1404.5 | 59.40 | -0.33% | 0.32x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 55.65 | 59.37 | -0.29% | 0.61x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 63.16 | 57.72 | -0.16% | 0.16x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ZEC/USD | 627.54 | 57.46 | -0.09% | 0.30x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XBT/USD | 44737.6 | 56.86 | -0.43% | 0.61x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 433.89 | 51.92 | -0.17% | 0.48x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.00841 | 50.78 | -0.16% | 0.38x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 360.51 | 97.31 | +0.39% | 2.55x | 10342 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FARTCOIN/USD | 0.06011 | 71.92 | +0.35% | 1.55x | 3729 | STRONG 76/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
