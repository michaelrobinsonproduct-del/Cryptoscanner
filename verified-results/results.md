# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T11:27:01.438768+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51574042628
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 391766b80cee7316b901473d91299f02ac48279d (atomic ledger/results publication)
**Ledger generation:** 5267 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.111 | 100.819 | 87.858 | +5.28% | -0.23% | 2.41x | 8.2 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1325 | 94.168 | 80.714 | +5.16% | -0.15% | 2.42x | 7.5 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003004 | 90.751 | 85.633 | +7.59% | +0.03% | 1.50x | 6.7 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 746.07 | 87.981 | 86.829 | +4.82% | -0.41% | 1.32x | 3.9 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1561.2 | 85.419 | 71.540 | +2.40% | -0.16% | 2.47x | 0.6 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.05933 | 82.234 | 76.247 | +7.79% | +2.11% | 0.54x | 16.9 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.461 | 80.293 | 73.669 | +6.68% | +0.82% | 1.25x | 12.2 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | STRONG 70/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XBT/USD | 48190.5 | 79.360 | 72.650 | +2.52% | -0.09% | 1.71x | 0.0 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | INJ/USD | 5.316 | 75.244 | 73.919 | +6.41% | -0.69% | 1.48x | 9.4 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2611 | 73.804 | 67.494 | +2.16% | -0.31% | 1.79x | 5.3 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 60.42 | 65.789 | 69.081 | +2.13% | -0.10% | 0.72x | 1.7 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78803 | 64.516 | 66.869 | +1.78% | +0.20% | 0.66x | 1.1 | 2026-12-24T11:26:52.501866+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.858 | 34.111 | -0.23% | 2.41x |
| 2 | ZEC/USD | 86.829 | 746.07 | -0.41% | 1.32x |
| 3 | PUMP/USD | 85.633 | 0.003004 | +0.03% | 1.50x |
| 4 | ENA/USD | 80.714 | 0.1325 | -0.15% | 2.42x |
| 5 | STRK/USD | 76.247 | 0.05933 | +2.11% | 0.54x |
| 6 | INJ/USD | 73.919 | 5.316 | -0.69% | 1.48x |
| 7 | LIGHTER/USD | 73.669 | 2.461 | +0.82% | 1.25x |
| 8 | XBT/USD | 72.650 | 48190.5 | -0.09% | 1.71x |
| 9 | ETH/USD | 71.540 | 1561.2 | -0.16% | 2.47x |
| 10 | SOL/USD | 69.081 | 60.42 | -0.10% | 0.72x |
| 11 | NEAR/USD | 67.494 | 2.2611 | -0.31% | 1.79x |
| 12 | XRP/USD | 66.869 | 0.78803 | +0.20% | 0.66x |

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

- Persisted scans: 5267; predictions: 50946; observations: 3180814.
- Matured sampled outcomes across 1/6/24/48h: 150576; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1101 (sampled only; not a success-rate estimate).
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

**Writer:** 51574042628 · **Generation:** 5267 · **Legacy run:** 51574042628
**Main quote time:** 2026-12-24T11:27:01.438768+00:00 · **Legacy report time:** 2026-12-24T11:27:45.138573+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.111 | 100.82 | -0.23% | 2.41x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1325 | 94.17 | -0.15% | 2.42x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.003004 | 90.75 | +0.03% | 1.50x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 746.07 | 87.98 | -0.41% | 1.32x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1561.2 | 85.42 | -0.16% | 2.47x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.05933 | 82.23 | +2.11% | 0.54x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 7 | LIGHTER/USD ⭐ | 2.461 | 80.29 | +0.82% | 1.25x | STRONG 80/100 | HIGH 66/100 | Watch |
| 8 | XBT/USD | 48190.5 | 79.36 | -0.09% | 1.71x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | INJ/USD | 5.316 | 75.24 | -0.69% | 1.48x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 10 | NEAR/USD | 2.2611 | 73.80 | -0.31% | 1.79x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 60.42 | 65.79 | -0.10% | 0.72x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.78803 | 64.52 | +0.20% | 0.66x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.461 | 76.33 | +0.82% | 1.25x | 2802 | STRONG 83/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
