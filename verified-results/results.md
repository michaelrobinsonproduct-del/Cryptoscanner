# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T18:47:48.817859+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49363898044
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22bf80fd8e76012cd963bebd9e935201948a36f3 (atomic ledger/results publication)
**Ledger generation:** 4145 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04152 | 87.968 | 76.081 | +8.10% | -0.62% | 4.50x | 19.3 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 2 | LTC/USD | 40.54 | 82.549 | 56.091 | +1.30% | +2.29% | 7.59x | 7.4 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SAPIEN/USD | 0.03912 | 80.963 | 75.788 | +8.76% | -0.28% | 1.66x | 2.6 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 4 | MON/USD | 0.00746 | 76.328 | 72.277 | +10.36% | +0.40% | 1.20x | 26.9 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ARB/USD | 0.101 | 66.393 | 46.915 | +2.33% | +0.90% | 4.80x | 9.9 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.28 | 65.764 | 63.653 | +1.35% | +0.31% | 1.06x | 1.6 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7678 | 62.645 | 60.579 | +4.79% | +0.54% | 0.94x | 13.0 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.0801 | 58.292 | 35.646 | +1.78% | +1.53% | 2.84x | 22.5 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | TAO/USD | 149.274 | 47.662 | 56.252 | +0.68% | -0.26% | 0.27x | 7.0 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.27804 | 43.759 | 41.812 | +0.67% | +0.04% | 1.17x | 0.8 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1018 | 42.495 | 43.381 | +1.09% | +0.59% | 0.62x | 9.8 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZRO/USD | 0.644 | 25.128 | 25.718 | +1.42% | +0.94% | 0.47x | 31.2 | 2026-12-14T18:47:40.569583+00:00 | Not calibrated | WEAK 33/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.081 | 0.04152 | -0.62% | 4.50x |
| 2 | SAPIEN/USD | 75.788 | 0.03912 | -0.28% | 1.66x |
| 3 | MON/USD | 72.277 | 0.00746 | +0.40% | 1.20x |
| 4 | HYPE/USD | 63.653 | 62.28 | +0.31% | 1.06x |
| 5 | TRUMP/USD | 60.579 | 0.7678 | +0.54% | 0.94x |
| 6 | TAO/USD | 56.252 | 149.274 | -0.26% | 0.27x |
| 7 | LTC/USD | 56.091 | 40.54 | +2.29% | 7.59x |
| 8 | ARB/USD | 46.915 | 0.101 | +0.90% | 4.80x |
| 9 | ENA/USD | 43.381 | 0.1018 | +0.59% | 0.62x |
| 10 | TRX/USD | 41.812 | 0.27804 | +0.04% | 1.17x |
| 11 | USELESS/USD | 35.646 | 0.0801 | +1.53% | 2.84x |
| 12 | ZRO/USD | 25.718 | 0.644 | +0.94% | 0.47x |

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

- Persisted scans: 4145; predictions: 39908; observations: 2507643.
- Matured sampled outcomes across 1/6/24/48h: 118541; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49363898044 · **Generation:** 4145 · **Legacy run:** 49363898044
**Main quote time:** 2026-12-14T18:47:48.817859+00:00 · **Legacy report time:** 2026-12-14T18:48:14.300433+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04152 | 87.97 | -0.62% | 4.50x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 2 | LTC/USD ⭐ | 40.54 | 82.55 | +2.29% | 7.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SAPIEN/USD | 0.03912 | 80.96 | -0.28% | 1.66x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 4 | MON/USD ⭐ | 0.00746 | 76.33 | +0.40% | 1.20x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 5 | ARB/USD ⭐ | 0.101 | 66.39 | +0.90% | 4.80x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 62.28 | 65.76 | +0.31% | 1.06x | STRONG 78/100 | HIGH 62/100 | Watch |
| 7 | TRUMP/USD | 0.7678 | 62.65 | +0.54% | 0.94x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 8 | USELESS/USD | 0.0801 | 58.29 | +1.53% | 2.84x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 9 | TAO/USD | 149.274 | 47.66 | -0.26% | 0.27x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.27804 | 43.76 | +0.04% | 1.17x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 11 | ENA/USD | 0.1018 | 42.50 | +0.59% | 0.62x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZRO/USD | 0.644 | 25.13 | +0.94% | 0.47x | WEAK 33/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00746 | 78.45 | +0.40% | 1.20x | 6268 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 2 | LTC/USD ⭐ | 40.55 | 75.26 | +2.29% | 7.59x | 13308 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 62.36 | 64.50 | +0.31% | 1.06x | 12990 | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | ARB/USD ⭐ | 0.101 | 54.79 | +0.90% | 4.80x | 1537 | STRONG 87/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** LTC/USD, MON/USD, ARB/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
