# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T21:36:05.862216+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49028606915
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8c8e54526d230a6daca85e4114a91c4d9b0ce7d7 (atomic ledger/results publication)
**Ledger generation:** 3940 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00716 | 74.766 | 78.041 | +10.15% | +0.14% | 0.60x | 14.0 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 723.32 | 74.094 | 59.639 | +0.89% | -0.11% | 8.94x | 3.2 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.81905 | 72.764 | 70.896 | +6.64% | -0.33% | 1.35x | 36.5 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ETH/USD | 1464.5 | 72.757 | 62.551 | +1.08% | +0.12% | 1.96x | 0.1 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 39.69 | 72.282 | 72.390 | +2.66% | -0.03% | 1.00x | 2.5 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XBT/USD | 47875.4 | 70.325 | 69.050 | +2.01% | +0.08% | 1.09x | 0.0 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRX/USD | 0.273072 | 64.866 | 48.601 | +2.02% | +0.25% | 8.69x | 2.5 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 8 | TAO/USD | 147.6904 | 62.378 | 47.549 | +0.66% | -0.03% | 14.28x | 4.5 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TNSR/USD | 0.0159 | 61.254 | 66.475 | +7.51% | +0.38% | 0.29x | 18.9 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.78141 | 57.854 | 61.555 | +0.95% | +0.14% | 0.56x | 0.1 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 57.49 | 57.849 | 56.574 | +0.35% | +0.00% | 1.13x | 1.7 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04714 | 38.337 | 41.690 | +1.09% | -0.08% | 0.71x | 2.1 | 2026-12-12T21:35:57.909323+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.041 | 0.00716 | +0.14% | 0.60x |
| 2 | LTC/USD | 72.390 | 39.69 | -0.03% | 1.00x |
| 3 | DGAI/USD | 70.896 | 0.81905 | -0.33% | 1.35x |
| 4 | XBT/USD | 69.050 | 47875.4 | +0.08% | 1.09x |
| 5 | TNSR/USD | 66.475 | 0.0159 | +0.38% | 0.29x |
| 6 | ETH/USD | 62.551 | 1464.5 | +0.12% | 1.96x |
| 7 | XRP/USD | 61.555 | 0.78141 | +0.14% | 0.56x |
| 8 | ZEC/USD | 59.639 | 723.32 | -0.11% | 8.94x |
| 9 | SOL/USD | 56.574 | 57.49 | +0.00% | 1.13x |
| 10 | TRX/USD | 48.601 | 0.273072 | +0.25% | 8.69x |
| 11 | TAO/USD | 47.549 | 147.6904 | -0.03% | 14.28x |
| 12 | HBAR/USD | 41.690 | 0.04714 | -0.08% | 0.71x |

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

- Persisted scans: 3940; predictions: 37517; observations: 2384236.
- Matured sampled outcomes across 1/6/24/48h: 109194; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 870 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49028606915 · **Generation:** 3940 · **Legacy run:** 49028606915
**Main quote time:** 2026-12-12T21:36:05.862216+00:00 · **Legacy report time:** 2026-12-12T21:36:56.044572+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00716 | 74.77 | +0.14% | 0.60x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 723.32 | 74.09 | -0.11% | 8.94x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.81905 | 72.76 | -0.33% | 1.35x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 4 | ETH/USD ⭐ | 1464.5 | 72.76 | +0.12% | 1.96x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 39.69 | 72.28 | -0.03% | 1.00x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 6 | XBT/USD ⭐ | 47875.4 | 70.33 | +0.08% | 1.09x | STRONG 70/100 | HIGH 62/100 | Watch |
| 7 | TRX/USD | 0.273072 | 64.87 | +0.25% | 8.69x | STRONG 87/100 | HIGH 60/100 | Watch |
| 8 | TAO/USD | 147.6904 | 62.38 | -0.03% | 14.28x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | TNSR/USD | 0.0159 | 61.25 | +0.38% | 0.29x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 10 | XRP/USD | 0.78141 | 57.85 | +0.14% | 0.56x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 57.49 | 57.85 | +0.00% | 1.13x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | HBAR/USD | 0.04714 | 38.34 | -0.08% | 0.71x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47906.1 | 77.44 | +0.08% | 1.09x | 116902 | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | AAVE/USD | 90.71 | 73.60 | +0.70% | 8.12x | 2767 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1465.42 | 66.69 | +0.12% | 1.96x | 25433 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD | 0.04192 | 65.62 | +0.10% | 1.42x | 3360 | MODERATE 68/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
