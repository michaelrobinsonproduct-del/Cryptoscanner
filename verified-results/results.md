# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T14:55:00.939965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48987671318
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a6ccc54b435d80f02d64795f1de59496786c6f5 (atomic ledger/results publication)
**Ledger generation:** 3910 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.84 | 80.904 | 73.855 | +3.05% | +0.56% | 1.43x | 5.0 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.83381 | 77.534 | 69.867 | +8.57% | +1.56% | 0.99x | 39.7 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ZEC/USD | 738.07 | 69.398 | 73.802 | +2.95% | -0.18% | 0.65x | 3.7 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XBT/USD | 48041.4 | 68.411 | 71.526 | +2.36% | +0.05% | 0.66x | 0.0 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 148.9351 | 67.876 | 57.213 | +1.51% | +0.13% | 2.00x | 4.7 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78517 | 66.129 | 64.510 | +1.43% | +0.17% | 1.07x | 1.0 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ADA/USD | 0.126118 | 65.419 | 49.645 | +0.82% | +0.15% | 10.72x | 3.5 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | FLR/USD | 0.004326 | 64.490 | 71.762 | +7.80% | -0.07% | 0.31x | 9.3 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0480061 | 64.227 | 47.547 | +1.54% | +0.34% | 6.26x | 0.8 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 58.11 | 62.451 | 63.298 | +1.43% | -0.03% | 0.93x | 3.4 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1472.63 | 60.524 | 66.480 | +1.64% | +0.07% | 0.37x | 0.1 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 452.08 | 59.896 | 45.227 | +1.47% | -0.07% | 2.65x | 4.0 | 2026-12-12T14:54:51.656903+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 73.855 | 39.84 | +0.56% | 1.43x |
| 2 | ZEC/USD | 73.802 | 738.07 | -0.18% | 0.65x |
| 3 | FLR/USD | 71.762 | 0.004326 | -0.07% | 0.31x |
| 4 | XBT/USD | 71.526 | 48041.4 | +0.05% | 0.66x |
| 5 | DGAI/USD | 69.867 | 0.83381 | +1.56% | 0.99x |
| 6 | ETH/USD | 66.480 | 1472.63 | +0.07% | 0.37x |
| 7 | XRP/USD | 64.510 | 0.78517 | +0.17% | 1.07x |
| 8 | SOL/USD | 63.298 | 58.11 | -0.03% | 0.93x |
| 9 | TAO/USD | 57.213 | 148.9351 | +0.13% | 2.00x |
| 10 | ADA/USD | 49.645 | 0.126118 | +0.15% | 10.72x |
| 11 | XDG/USD | 47.547 | 0.0480061 | +0.34% | 6.26x |
| 12 | BNB/USD | 45.227 | 452.08 | -0.07% | 2.65x |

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

- Persisted scans: 3910; predictions: 37157; observations: 2366195.
- Matured sampled outcomes across 1/6/24/48h: 107742; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 834 (sampled only; not a success-rate estimate).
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

**Writer:** 48987671318 · **Generation:** 3910 · **Legacy run:** 48987671318
**Main quote time:** 2026-12-12T14:55:00.939965+00:00 · **Legacy report time:** 2026-12-12T14:55:34.824675+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.84 | 80.90 | +0.56% | 1.43x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.83381 | 77.53 | +1.56% | 0.99x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 3 | ZEC/USD | 738.07 | 69.40 | -0.18% | 0.65x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | XBT/USD | 48041.4 | 68.41 | +0.05% | 0.66x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD ⭐ | 148.9351 | 67.88 | +0.13% | 2.00x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD | 0.78517 | 66.13 | +0.17% | 1.07x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | ADA/USD | 0.126118 | 65.42 | +0.15% | 10.72x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | FLR/USD | 0.004326 | 64.49 | -0.07% | 0.31x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 9 | XDG/USD | 0.0480061 | 64.23 | +0.34% | 6.26x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 58.11 | 62.45 | -0.03% | 0.93x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1472.63 | 60.52 | +0.07% | 0.37x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 452.08 | 59.90 | -0.07% | 2.65x | MODERATE 60/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.83428 | 85.08 | +2.02% | 1.05x | 37015 | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 2 | LTC/USD ⭐ | 39.78 | 78.51 | +0.53% | 1.05x | 21420 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | PONS/USD | 0.1346 | 71.91 | +0.15% | 1.15x | 4454 | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD ⭐ | 148.9351 | 65.60 | +0.47% | 12.04x | 5566 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, DGAI/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
