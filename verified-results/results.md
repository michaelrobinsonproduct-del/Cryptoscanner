# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T19:10:43.184319+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49013856318
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a542f5ea528b26d753520ab8b9f20812e44aff3 (atomic ledger/results publication)
**Ledger generation:** 3930 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00696 | 91.980 | 65.668 | +7.08% | +2.97% | 2.15x | 28.7 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | FLR/USD | 0.004323 | 82.901 | 67.291 | +7.72% | +1.98% | 1.57x | 18.5 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.8345 | 82.868 | 79.968 | +8.66% | +0.58% | 1.00x | 19.4 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 339.09 | 72.035 | 56.902 | +0.29% | +0.03% | 4.52x | 0.3 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 39.76 | 65.299 | 72.400 | +2.85% | -0.28% | 0.43x | 5.0 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | JUP/USD | 0.20133 | 60.717 | 48.470 | +3.08% | +2.11% | 1.17x | 11.4 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XBT/USD | 47717.4 | 59.633 | 66.452 | +1.67% | +0.08% | 0.28x | 0.5 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77991 | 54.039 | 59.943 | +0.75% | +0.15% | 0.34x | 0.6 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1459.83 | 53.657 | 60.295 | +0.76% | +0.11% | 0.28x | 0.1 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 724.24 | 52.887 | 60.471 | +1.02% | +0.18% | 0.15x | 3.3 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.272346 | 47.806 | 48.499 | +1.75% | +0.02% | 0.92x | 1.3 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 57.44 | 47.324 | 55.962 | +0.26% | +0.05% | 0.11x | 1.7 | 2026-12-12T19:10:35.707568+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 79.968 | 0.8345 | +0.58% | 1.00x |
| 2 | LTC/USD | 72.400 | 39.76 | -0.28% | 0.43x |
| 3 | FLR/USD | 67.291 | 0.004323 | +1.98% | 1.57x |
| 4 | XBT/USD | 66.452 | 47717.4 | +0.08% | 0.28x |
| 5 | MON/USD | 65.668 | 0.00696 | +2.97% | 2.15x |
| 6 | ZEC/USD | 60.471 | 724.24 | +0.18% | 0.15x |
| 7 | ETH/USD | 60.295 | 1459.83 | +0.11% | 0.28x |
| 8 | XRP/USD | 59.943 | 0.77991 | +0.15% | 0.34x |
| 9 | XMR/USD | 56.902 | 339.09 | +0.03% | 4.52x |
| 10 | SOL/USD | 55.962 | 57.44 | +0.05% | 0.11x |
| 11 | TRX/USD | 48.499 | 0.272346 | +0.02% | 0.92x |
| 12 | JUP/USD | 48.470 | 0.20133 | +2.11% | 1.17x |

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

- Persisted scans: 3930; predictions: 37397; observations: 2378216.
- Matured sampled outcomes across 1/6/24/48h: 108677; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 859 (sampled only; not a success-rate estimate).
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

**Writer:** 49013856318 · **Generation:** 3930 · **Legacy run:** 49013856318
**Main quote time:** 2026-12-12T19:10:43.184319+00:00 · **Legacy report time:** 2026-12-12T19:11:30.032857+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00696 | 91.98 | +2.97% | 2.15x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | FLR/USD ⭐ | 0.004323 | 82.90 | +1.98% | 1.57x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 3 | DGAI/USD | 0.8345 | 82.87 | +0.58% | 1.00x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD | 339.09 | 72.03 | +0.03% | 4.52x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 39.76 | 65.30 | -0.28% | 0.43x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | JUP/USD ⭐ | 0.20133 | 60.72 | +2.11% | 1.17x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 7 | XBT/USD | 47717.4 | 59.63 | +0.08% | 0.28x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.77991 | 54.04 | +0.15% | 0.34x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1459.83 | 53.66 | +0.11% | 0.28x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 724.24 | 52.89 | +0.18% | 0.15x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.272346 | 47.81 | +0.02% | 0.92x | WEAK 44/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 57.44 | 47.32 | +0.05% | 0.11x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00697 | 84.65 | +2.97% | 2.15x | 2522 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | FLR/USD ⭐ | 0.00432 | 75.75 | +1.98% | 1.57x | 2231 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 3 | JUP/USD ⭐ | 0.20172 | 60.55 | +2.11% | 1.17x | 1510 | STRONG 70/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** MON/USD, FLR/USD, JUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
