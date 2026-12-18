# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T14:12:06.605032+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50311266243
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1bc191c589e580a5071f2bc09774b0365e716bd8 (atomic ledger/results publication)
**Ledger generation:** 4592 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.018 | 83.879 | 65.807 | +3.57% | +0.75% | 2.43x | 15.2 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 63.22 | 77.319 | 62.160 | +1.14% | +0.03% | 3.31x | 1.6 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 7.50343 | 71.451 | 56.435 | +0.73% | +0.00% | 4.25x | 2.7 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00809 | 62.310 | 49.157 | +1.51% | -0.37% | 3.17x | 24.8 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | CC/USD | 0.07462 | 58.582 | 52.535 | +1.95% | -0.45% | 1.83x | 1.3 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.0372 | 53.735 | 36.633 | +1.73% | +0.42% | 5.32x | 19.1 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002594 | 46.140 | 55.584 | +2.94% | -0.46% | 0.29x | 7.7 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.280408 | 40.505 | 45.745 | +0.79% | +0.06% | 0.45x | 1.7 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1395 | 33.444 | 30.561 | +0.94% | +0.29% | 1.14x | 14.3 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | EIGEN/USD | 0.0741 | 29.812 | 38.273 | +3.78% | -0.54% | 0.42x | 40.7 | 2026-12-18T14:12:00.230566+00:00 | Not calibrated | WEAK 5/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.807 | 27.018 | +0.75% | 2.43x |
| 2 | HYPE/USD | 62.160 | 63.22 | +0.03% | 3.31x |
| 3 | LINK/USD | 56.435 | 7.50343 | +0.00% | 4.25x |
| 4 | PUMP/USD | 55.584 | 0.002594 | -0.46% | 0.29x |
| 5 | CC/USD | 52.535 | 0.07462 | -0.45% | 1.83x |
| 6 | MON/USD | 49.157 | 0.00809 | -0.37% | 3.17x |
| 7 | TRX/USD | 45.745 | 0.280408 | +0.06% | 0.45x |
| 8 | EIGEN/USD | 38.273 | 0.0741 | -0.54% | 0.42x |
| 9 | PIEVERSE/USD | 36.633 | 4.0372 | +0.42% | 5.32x |
| 10 | PONS/USD | 30.561 | 0.1395 | +0.29% | 1.14x |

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

- Persisted scans: 4592; predictions: 44968; observations: 2775126.
- Matured sampled outcomes across 1/6/24/48h: 134513; gap abstentions: 41363. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50311266243 · **Generation:** 4592 · **Legacy run:** 50311266243
**Main quote time:** 2026-12-18T14:12:06.605032+00:00 · **Legacy report time:** 2026-12-18T14:12:44.050738+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.018 | 83.88 | +0.75% | 2.43x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 63.22 | 77.32 | +0.03% | 3.31x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 7.50343 | 71.45 | +0.00% | 4.25x | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00809 | 62.31 | -0.37% | 3.17x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 5 | CC/USD | 0.07462 | 58.58 | -0.45% | 1.83x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 6 | PIEVERSE/USD ⭐ | 4.0372 | 53.74 | +0.42% | 5.32x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 7 | PUMP/USD | 0.002594 | 46.14 | -0.46% | 0.29x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.280408 | 40.51 | +0.06% | 0.45x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 9 | PONS/USD | 0.1395 | 33.44 | +0.29% | 1.14x | MODERATE 47/100 | VERY_HIGH 80/100 | Watch |
| 10 | EIGEN/USD | 0.0741 | 29.81 | -0.54% | 0.42x | WEAK 5/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.072 | 86.43 | +0.75% | 2.43x | 8192 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 4.048 | 57.73 | +0.42% | 5.32x | 2722 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
