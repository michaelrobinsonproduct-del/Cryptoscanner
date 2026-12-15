# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T03:28:00.449352+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49454740730
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0da566d9769b779dc9630a0ecbf89485fa631495 (atomic ledger/results publication)
**Ledger generation:** 4198 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 355.73 | 64.261 | 55.753 | +0.71% | +1.05% | 1.33x | 8.4 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00767 | 63.064 | 67.950 | +5.50% | -2.42% | 1.72x | 26.0 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | ENA/USD | 0.1 | 59.528 | 41.507 | +0.50% | +0.60% | 5.69x | 10.0 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | QNT/USD | 112.22 | 57.520 | 45.178 | +0.93% | -0.53% | 2.63x | 8.0 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09282 | 54.603 | 52.505 | +2.00% | +1.15% | 0.64x | 10.8 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.07027 | 41.185 | 36.715 | +0.46% | +0.82% | 1.04x | 5.7 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003544 | 37.928 | 34.075 | +1.29% | +0.51% | 1.13x | 11.3 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.458 | 33.909 | 32.006 | +0.25% | +0.34% | 1.02x | 9.6 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 9 | TRX/USD | 0.279287 | 32.166 | 40.790 | +0.38% | +0.01% | 0.13x | 1.8 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XAUT/USD | 3676.1 | 29.176 | 38.433 | +0.80% | +0.10% | 0.02x | 0.3 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | TIA/USD | 0.228 | 28.836 | 35.347 | +1.06% | +0.44% | 0.13x | 8.8 | 2026-12-15T03:27:54.340908+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 67.950 | 0.00767 | -2.42% | 1.72x |
| 2 | XMR/USD | 55.753 | 355.73 | +1.05% | 1.33x |
| 3 | ALGO/USD | 52.505 | 0.09282 | +1.15% | 0.64x |
| 4 | QNT/USD | 45.178 | 112.22 | -0.53% | 2.63x |
| 5 | ENA/USD | 41.507 | 0.1 | +0.60% | 5.69x |
| 6 | TRX/USD | 40.790 | 0.279287 | +0.01% | 0.13x |
| 7 | XAUT/USD | 38.433 | 3676.1 | +0.10% | 0.02x |
| 8 | CC/USD | 36.715 | 0.07027 | +0.82% | 1.04x |
| 9 | TIA/USD | 35.347 | 0.228 | +0.44% | 0.13x |
| 10 | BILL/USD | 34.075 | 0.003544 | +0.51% | 1.13x |
| 11 | PEARL/USD | 32.006 | 1.458 | +0.34% | 1.02x |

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

- Persisted scans: 4198; predictions: 40319; observations: 2539542.
- Matured sampled outcomes across 1/6/24/48h: 120380; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 978 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49454740730 · **Generation:** 4198 · **Legacy run:** 49454740730
**Main quote time:** 2026-12-15T03:28:00.449352+00:00 · **Legacy report time:** 2026-12-15T03:28:30.192268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 355.73 | 64.26 | +1.05% | 1.33x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00767 | 63.06 | -2.42% | 1.72x | WEAK 42/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | ENA/USD | 0.1 | 59.53 | +0.60% | 5.69x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | QNT/USD | 112.22 | 57.52 | -0.53% | 2.63x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.09282 | 54.60 | +1.15% | 0.64x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.07027 | 41.18 | +0.82% | 1.04x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 7 | BILL/USD | 0.003544 | 37.93 | +0.51% | 1.13x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 8 | PEARL/USD | 1.458 | 33.91 | +0.34% | 1.02x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 9 | TRX/USD | 0.279287 | 32.17 | +0.01% | 0.13x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 10 | XAUT/USD | 3676.1 | 29.18 | +0.10% | 0.02x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 11 | TIA/USD | 0.228 | 28.84 | +0.44% | 0.13x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRAC/USD | 0.2147 | 69.86 | +1.44% | 1.26x | 1931 | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 2 | NIGHT/USD | 0.03448 | 53.96 | +0.61% | 2.97x | 20226 | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 356.31 | 51.95 | +1.05% | 1.33x | 10648 | STRONG 76/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
