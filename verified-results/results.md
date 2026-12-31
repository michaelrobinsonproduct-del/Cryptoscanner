# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T08:10:31.774445+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52928254863
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c825fef71e88c67b3cf470db4fdc552b59f4285 (atomic ledger/results publication)
**Ledger generation:** 6031 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1049.24 | 111.050 | 97.713 | +7.79% | -0.33% | 6.56x | 4.6 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.10722 | 108.638 | 98.134 | +10.16% | +0.89% | 1.61x | 3.7 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.08151 | 96.923 | 94.490 | +10.76% | +0.10% | 1.19x | 11.0 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 4 | DASH/USD | 36.357 | 87.703 | 95.386 | +6.26% | -0.09% | 0.28x | 6.9 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.57 | 86.695 | 90.250 | +5.14% | -0.47% | 0.88x | 1.4 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ATOM/USD | 0.9914 | 82.821 | 69.013 | +8.26% | +0.19% | 2.28x | 15.1 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0479131 | 79.051 | 66.733 | +1.88% | -0.54% | 2.86x | 0.0 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1638.96 | 70.171 | 74.461 | +2.78% | -0.40% | 0.77x | 0.1 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 51061.2 | 68.289 | 70.598 | +2.23% | -0.31% | 0.92x | 0.0 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LTC/USD | 41.48 | 66.870 | 75.598 | +3.29% | -0.07% | 0.16x | 4.8 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | AERO/USD | 0.4351 | 62.773 | 72.294 | +7.46% | -0.53% | 0.31x | 13.8 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.76264 | 61.755 | 60.185 | +0.81% | -0.51% | 1.41x | 0.9 | 2026-12-31T08:10:25.478906+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.134 | 0.10722 | +0.89% | 1.61x |
| 2 | ZEC/USD | 97.713 | 1049.24 | -0.33% | 6.56x |
| 3 | DASH/USD | 95.386 | 36.357 | -0.09% | 0.28x |
| 4 | STRK/USD | 94.490 | 0.08151 | +0.10% | 1.19x |
| 5 | HYPE/USD | 90.250 | 69.57 | -0.47% | 0.88x |
| 6 | LTC/USD | 75.598 | 41.48 | -0.07% | 0.16x |
| 7 | ETH/USD | 74.461 | 1638.96 | -0.40% | 0.77x |
| 8 | AERO/USD | 72.294 | 0.4351 | -0.53% | 0.31x |
| 9 | XBT/USD | 70.598 | 51061.2 | -0.31% | 0.92x |
| 10 | ATOM/USD | 69.013 | 0.9914 | +0.19% | 2.28x |
| 11 | XDG/USD | 66.733 | 0.0479131 | -0.54% | 2.86x |
| 12 | XRP/USD | 60.185 | 0.76264 | -0.51% | 1.41x |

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

- Persisted scans: 6031; predictions: 58392; observations: 3642298.
- Matured sampled outcomes across 1/6/24/48h: 179263; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1223 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52928254863 · **Generation:** 6031 · **Legacy run:** 52928254863
**Main quote time:** 2026-12-31T08:10:31.774445+00:00 · **Legacy report time:** 2026-12-31T08:11:22.154046+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 1049.24 | 111.05 | -0.33% | 6.56x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.10722 | 108.64 | +0.89% | 1.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.08151 | 96.92 | +0.10% | 1.19x | STRONG 78/100 | HIGH 68/100 | Watch |
| 4 | DASH/USD | 36.357 | 87.70 | -0.09% | 0.28x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 69.57 | 86.69 | -0.47% | 0.88x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 6 | ATOM/USD | 0.9914 | 82.82 | +0.19% | 2.28x | STRONG 81/100 | VERY_HIGH 73/100 | Watch |
| 7 | XDG/USD | 0.0479131 | 79.05 | -0.54% | 2.86x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1638.96 | 70.17 | -0.40% | 0.77x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 51061.2 | 68.29 | -0.31% | 0.92x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | LTC/USD | 41.48 | 66.87 | -0.07% | 0.16x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | AERO/USD | 0.4351 | 62.77 | -0.53% | 0.31x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 12 | XRP/USD | 0.76264 | 61.76 | -0.51% | 1.41x | MODERATE 51/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10702 | 90.09 | +0.89% | 1.61x | 16992 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.08172 | 86.07 | +0.10% | 1.19x | 21423 | STRONG 73/100 | HIGH 68/100 | Watch |

**Same-run overlap:** CC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
