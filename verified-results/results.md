# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T06:59:49.914167+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49738951581
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f8b8da186ca3396d1001b06e916ea4901120110c (atomic ledger/results publication)
**Ledger generation:** 4350 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.1233 | 99.278 | 84.345 | +4.65% | -0.01% | 2.81x | 6.4 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8131 | 78.272 | 73.368 | +7.27% | +0.54% | 1.22x | 9.8 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LTC/USD | 42.03 | 74.381 | 77.096 | +3.50% | -0.09% | 0.78x | 4.8 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 357.29 | 72.180 | 67.490 | +2.28% | -0.10% | 1.52x | 7.0 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.85 | 65.883 | 63.458 | +1.32% | -0.33% | 1.41x | 1.6 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1479 | 62.244 | 69.744 | +7.72% | -0.47% | 0.49x | 13.5 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | XBT/USD | 44354.6 | 59.716 | 56.823 | +0.26% | -0.11% | 1.34x | 0.0 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.569 | 58.523 | 48.173 | +1.44% | -0.11% | 2.09x | 1.8 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZEC/USD | 624.38 | 57.834 | 62.011 | +1.20% | -0.49% | 0.82x | 2.7 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SOL/USD | 55.29 | 56.942 | 60.096 | +0.86% | -0.09% | 0.73x | 1.8 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1391.31 | 54.558 | 61.131 | +0.88% | -0.22% | 0.45x | 0.1 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.280793 | 41.992 | 45.109 | +0.74% | -0.18% | 0.78x | 1.6 | 2026-12-16T06:59:41.477072+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 84.345 | 151.1233 | -0.01% | 2.81x |
| 2 | LTC/USD | 77.096 | 42.03 | -0.09% | 0.78x |
| 3 | TRUMP/USD | 73.368 | 0.8131 | +0.54% | 1.22x |
| 4 | PONS/USD | 69.744 | 0.1479 | -0.47% | 0.49x |
| 5 | XMR/USD | 67.490 | 357.29 | -0.10% | 1.52x |
| 6 | HYPE/USD | 63.458 | 62.85 | -0.33% | 1.41x |
| 7 | ZEC/USD | 62.011 | 624.38 | -0.49% | 0.82x |
| 8 | ETH/USD | 61.131 | 1391.31 | -0.22% | 0.45x |
| 9 | SOL/USD | 60.096 | 55.29 | -0.09% | 0.73x |
| 10 | XBT/USD | 56.823 | 44354.6 | -0.11% | 1.34x |
| 11 | AVAX/USD | 48.173 | 5.569 | -0.11% | 2.09x |
| 12 | TRX/USD | 45.109 | 0.280793 | -0.18% | 0.78x |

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

- Persisted scans: 4350; predictions: 42094; observations: 2630056.
- Matured sampled outcomes across 1/6/24/48h: 123890; gap abstentions: 39342. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49738951581 · **Generation:** 4350 · **Legacy run:** 49738951581
**Main quote time:** 2026-12-16T06:59:49.914167+00:00 · **Legacy report time:** 2026-12-16T07:00:17.521715+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.1233 | 99.28 | -0.01% | 2.81x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8131 | 78.27 | +0.54% | 1.22x | STRONG 84/100 | HIGH 67/100 | Watch |
| 3 | LTC/USD | 42.03 | 74.38 | -0.09% | 0.78x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD | 357.29 | 72.18 | -0.10% | 1.52x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 62.85 | 65.88 | -0.33% | 1.41x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | PONS/USD | 0.1479 | 62.24 | -0.47% | 0.49x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 7 | XBT/USD | 44354.6 | 59.72 | -0.11% | 1.34x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 8 | AVAX/USD | 5.569 | 58.52 | -0.11% | 2.09x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | ZEC/USD | 624.38 | 57.83 | -0.49% | 0.82x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | SOL/USD | 55.29 | 56.94 | -0.09% | 0.73x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1391.31 | 54.56 | -0.22% | 0.45x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.280793 | 41.99 | -0.18% | 0.78x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.2134 | 94.18 | +0.39% | 3.11x | 8407 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.813 | 74.90 | +0.53% | 1.33x | 4732 | STRONG 87/100 | HIGH 66/100 | Watch |
| 3 | PENGU/USD | 0.003101 | 67.10 | +0.06% | 3.72x | 2750 | STRONG 79/100 | HIGH 60/100 | Watch |
| 4 | BILL/USD | 0.003527 | 62.50 | +0.51% | 1.88x | 2539 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TAO/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
