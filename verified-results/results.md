# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T00:27:30.278247+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49428754388
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28fd4f6a4b14f279aa08ad418fcca018b656f73b (atomic ledger/results publication)
**Ledger generation:** 4179 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09161 | 65.036 | 46.293 | +0.67% | +0.75% | 9.87x | 6.6 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 39.79 | 50.031 | 55.667 | +0.45% | -0.43% | 0.65x | 5.0 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | STRK/USD | 0.04255 | 49.750 | 31.768 | +0.52% | +2.69% | 1.45x | 33.0 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 4 | POL/USD | 0.05835 | 45.638 | 29.521 | +0.34% | +0.22% | 2.71x | 8.6 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 5 | MON/USD | 0.00736 | 41.282 | 36.129 | +1.24% | +0.96% | 1.04x | 27.1 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | CC/USD | 0.07018 | 32.106 | 36.599 | +0.33% | +0.10% | 0.50x | 2.9 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | XAUT/USD | 3661.1 | 31.494 | 34.549 | +0.39% | +0.37% | 0.51x | 0.3 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | INJ/USD | 4.638 | 29.227 | 38.031 | +0.32% | -0.32% | 0.28x | 6.5 | 2026-12-15T00:27:25.741632+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 55.667 | 39.79 | -0.43% | 0.65x |
| 2 | ALGO/USD | 46.293 | 0.09161 | +0.75% | 9.87x |
| 3 | INJ/USD | 38.031 | 4.638 | -0.32% | 0.28x |
| 4 | CC/USD | 36.599 | 0.07018 | +0.10% | 0.50x |
| 5 | MON/USD | 36.129 | 0.00736 | +0.96% | 1.04x |
| 6 | XAUT/USD | 34.549 | 3661.1 | +0.37% | 0.51x |
| 7 | STRK/USD | 31.768 | 0.04255 | +2.69% | 1.45x |
| 8 | POL/USD | 29.521 | 0.05835 | +0.22% | 2.71x |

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

- Persisted scans: 4179; predictions: 40150; observations: 2528104.
- Matured sampled outcomes across 1/6/24/48h: 119805; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49428754388 · **Generation:** 4179 · **Legacy run:** 49428754388
**Main quote time:** 2026-12-15T00:27:30.278247+00:00 · **Legacy report time:** 2026-12-15T00:27:55.496410+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09161 | 65.04 | +0.75% | 9.87x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 39.79 | 50.03 | -0.43% | 0.65x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | STRK/USD ⭐ | 0.04255 | 49.75 | +2.69% | 1.45x | STRONG 70/100 | HIGH 67/100 | Watch |
| 4 | POL/USD ⭐ | 0.05835 | 45.64 | +0.22% | 2.71x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | MON/USD ⭐ | 0.00736 | 41.28 | +0.96% | 1.04x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 6 | CC/USD | 0.07018 | 32.11 | +0.10% | 0.50x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 7 | XAUT/USD | 3661.1 | 31.49 | +0.37% | 0.51x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 8 | INJ/USD | 4.638 | 29.23 | -0.32% | 0.28x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09161 | 51.11 | +0.75% | 9.87x | 6762 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04255 | 46.80 | +2.69% | 1.45x | 7139 | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | MON/USD ⭐ | 0.00736 | 46.46 | +0.96% | 1.04x | 6564 | MODERATE 63/100 | HIGH 68/100 | Watch |
| 4 | POL/USD ⭐ | 0.05835 | 27.98 | +0.22% | 2.71x | 1858 | STRONG 79/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, STRK/USD, POL/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
