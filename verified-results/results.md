# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T18:10:47.759778+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52808972758
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fb5bdd6176829cd539798f415a46c900579ab229 (atomic ledger/results publication)
**Ledger generation:** 5969 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 941.7 | 96.658 | 99.947 | +8.89% | -0.44% | 0.89x | 0.1 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.09568 | 91.123 | 98.432 | +6.81% | +0.02% | 0.26x | 3.1 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4161 | 89.568 | 94.877 | +5.99% | -0.56% | 0.75x | 4.1 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | UNI/USD | 4.6964 | 88.980 | 81.648 | +4.06% | -0.23% | 1.85x | 3.4 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003478 | 83.569 | 87.860 | +6.13% | -0.26% | 0.70x | 2.9 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11945 | 82.317 | 87.015 | +5.11% | -0.22% | 0.64x | 7.5 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 48334.4 | 73.711 | 59.529 | +0.65% | -0.16% | 2.72x | 0.0 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1555.26 | 72.334 | 63.272 | +1.24% | -0.24% | 2.03x | 0.8 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | GENIUS/USD | 0.2231 | 70.812 | 67.389 | +7.93% | +0.04% | 1.32x | 17.9 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04224 | 70.591 | 78.344 | +3.50% | -0.02% | 0.24x | 2.4 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | JTO/USD | 0.17805 | 68.120 | 57.269 | +3.88% | -0.83% | 14.29x | 1.7 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.003423 | 63.717 | 47.691 | +0.29% | +0.21% | 14.32x | 5.9 | 2026-12-30T18:10:41.276125+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.947 | 941.7 | -0.44% | 0.89x |
| 2 | CC/USD | 98.432 | 0.09568 | +0.02% | 0.26x |
| 3 | NEAR/USD | 94.877 | 2.4161 | -0.56% | 0.75x |
| 4 | PENGU/USD | 87.860 | 0.003478 | -0.26% | 0.70x |
| 5 | ALGO/USD | 87.015 | 0.11945 | -0.22% | 0.64x |
| 6 | UNI/USD | 81.648 | 4.6964 | -0.23% | 1.85x |
| 7 | NIGHT/USD | 78.344 | 0.04224 | -0.02% | 0.24x |
| 8 | GENIUS/USD | 67.389 | 0.2231 | +0.04% | 1.32x |
| 9 | ETH/USD | 63.272 | 1555.26 | -0.24% | 2.03x |
| 10 | XBT/USD | 59.529 | 48334.4 | -0.16% | 2.72x |
| 11 | JTO/USD | 57.269 | 0.17805 | -0.83% | 14.29x |
| 12 | PUMP/USD | 47.691 | 0.003423 | +0.21% | 14.32x |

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

- Persisted scans: 5969; predictions: 57658; observations: 3604770.
- Matured sampled outcomes across 1/6/24/48h: 176045; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52808972758 · **Generation:** 5969 · **Legacy run:** 52808972758
**Main quote time:** 2026-12-30T18:10:47.759778+00:00 · **Legacy report time:** 2026-12-30T18:11:37.421455+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 941.7 | 96.66 | -0.44% | 0.89x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | CC/USD | 0.09568 | 91.12 | +0.02% | 0.26x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD | 2.4161 | 89.57 | -0.56% | 0.75x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | UNI/USD | 4.6964 | 88.98 | -0.23% | 1.85x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | PENGU/USD | 0.003478 | 83.57 | -0.26% | 0.70x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 6 | ALGO/USD | 0.11945 | 82.32 | -0.22% | 0.64x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 48334.4 | 73.71 | -0.16% | 2.72x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1555.26 | 72.33 | -0.24% | 2.03x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | GENIUS/USD | 0.2231 | 70.81 | +0.04% | 1.32x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 10 | NIGHT/USD | 0.04224 | 70.59 | -0.02% | 0.24x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | JTO/USD | 0.17805 | 68.12 | -0.83% | 14.29x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 12 | PUMP/USD | 0.003423 | 63.72 | +0.21% | 14.32x | STRONG 87/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
