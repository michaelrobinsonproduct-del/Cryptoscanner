# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T23:14:58.191207+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49928524923
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 906caca09b27ab30482e294bae9c6886c06c1328 (atomic ledger/results publication)
**Ledger generation:** 4432 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.658 | 89.260 | 89.240 | +7.12% | -0.09% | 1.05x | 8.5 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 2 | RIVER/USD | 0.879 | 89.049 | 67.105 | +6.42% | +1.39% | 2.87x | 20.5 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1009 | 84.908 | 67.914 | +4.67% | +0.40% | 3.48x | 19.8 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 644.75 | 80.906 | 85.397 | +4.50% | +0.20% | 0.45x | 2.2 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.91 | 79.612 | 64.135 | +1.42% | +0.10% | 3.41x | 1.6 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.6e-06 | 77.309 | 72.083 | +4.14% | +0.08% | 1.48x | 2.8 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 150.2656 | 75.750 | 78.391 | +4.05% | +0.71% | 0.38x | 10.0 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.301 | 62.090 | 66.015 | +6.92% | +0.52% | 0.35x | 26.1 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | FARTCOIN/USD | 0.06255 | 59.126 | 67.407 | +7.55% | -0.51% | 0.43x | 31.9 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.652 | 58.344 | 60.177 | +2.95% | +0.37% | 0.63x | 1.8 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.2797 | 50.098 | 44.380 | +0.34% | -0.13% | 1.64x | 0.0 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8238 | 42.614 | 41.385 | +0.76% | +0.42% | 0.91x | 3.7 | 2026-12-16T23:14:50.945500+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.240 | 24.658 | -0.09% | 1.05x |
| 2 | ZEC/USD | 85.397 | 644.75 | +0.20% | 0.45x |
| 3 | TAO/USD | 78.391 | 150.2656 | +0.71% | 0.38x |
| 4 | PEPE/USD | 72.083 | 3.6e-06 | +0.08% | 1.48x |
| 5 | ENA/USD | 67.914 | 0.1009 | +0.40% | 3.48x |
| 6 | FARTCOIN/USD | 67.407 | 0.06255 | -0.51% | 0.43x |
| 7 | RIVER/USD | 67.105 | 0.879 | +1.39% | 2.87x |
| 8 | LIGHTER/USD | 66.015 | 2.301 | +0.52% | 0.35x |
| 9 | HYPE/USD | 64.135 | 62.91 | +0.10% | 3.41x |
| 10 | AVAX/USD | 60.177 | 5.652 | +0.37% | 0.63x |
| 11 | TRX/USD | 44.380 | 0.2797 | -0.13% | 1.64x |
| 12 | UNI/USD | 41.385 | 3.8238 | +0.42% | 0.91x |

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

- Persisted scans: 4432; predictions: 43065; observations: 2679285.
- Matured sampled outcomes across 1/6/24/48h: 126811; gap abstentions: 40448. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49928524923 · **Generation:** 4432 · **Legacy run:** 49928524923
**Main quote time:** 2026-12-16T23:14:58.191207+00:00 · **Legacy report time:** 2026-12-16T23:15:28.830232+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.658 | 89.26 | -0.09% | 1.05x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 2 | RIVER/USD ⭐ | 0.879 | 89.05 | +1.39% | 2.87x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1009 | 84.91 | +0.40% | 3.48x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ZEC/USD | 644.75 | 80.91 | +0.20% | 0.45x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 62.91 | 79.61 | +0.10% | 3.41x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD | 3.6e-06 | 77.31 | +0.08% | 1.48x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 150.2656 | 75.75 | +0.71% | 0.38x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | LIGHTER/USD | 2.301 | 62.09 | +0.52% | 0.35x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 9 | FARTCOIN/USD | 0.06255 | 59.13 | -0.51% | 0.43x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 10 | AVAX/USD | 5.652 | 58.34 | +0.37% | 0.63x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.2797 | 50.10 | -0.13% | 1.64x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 12 | UNI/USD | 3.8238 | 42.61 | +0.42% | 0.91x | MODERATE 51/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.101 | 87.99 | +0.30% | 3.42x | 5223 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.592 | 84.14 | +0.15% | 1.37x | 11070 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | RIVER/USD ⭐ | 0.8815 | 76.61 | +0.79% | 2.62x | 2195 | STRONG 98/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** VVV/USD, RIVER/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
