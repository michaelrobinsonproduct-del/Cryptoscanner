# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T20:51:09.197851+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51663946041
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 34354b81613bb61656486b6ae39c5d8ad012fb59 (atomic ledger/results publication)
**Ledger generation:** 5310 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003019 | 93.075 | 82.598 | +8.13% | -0.10% | 2.10x | 9.9 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 753.22 | 91.017 | 95.408 | +5.83% | +0.78% | 0.17x | 0.8 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79577 | 77.371 | 74.375 | +2.78% | +0.07% | 1.26x | 0.1 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00876 | 76.159 | 62.298 | +4.78% | -0.23% | 3.34x | 11.4 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | VVV/USD | 33.555 | 75.745 | 75.675 | +3.56% | +0.51% | 0.75x | 7.7 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SOL/USD | 60.07 | 73.739 | 64.935 | +1.54% | +0.22% | 1.77x | 1.7 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 48350 | 71.948 | 75.026 | +2.86% | -0.01% | 0.70x | 0.0 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BABY/USD | 0.005047 | 65.802 | 76.415 | +8.77% | -0.51% | 0.19x | 2.0 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ETH/USD | 1541.22 | 62.627 | 62.622 | +1.09% | +0.18% | 0.91x | 0.1 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 10 | CC/USD | 0.082 | 57.905 | 61.103 | +3.80% | -0.39% | 0.87x | 1.2 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 68.81 | 56.211 | 61.260 | +1.00% | +0.35% | 0.32x | 1.5 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | GBP/USD | 1.27898 | 52.899 | 57.251 | +0.33% | +0.02% | 0.56x | 0.1 | 2026-12-24T20:51:00.750929+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.408 | 753.22 | +0.78% | 0.17x |
| 2 | PUMP/USD | 82.598 | 0.003019 | -0.10% | 2.10x |
| 3 | BABY/USD | 76.415 | 0.005047 | -0.51% | 0.19x |
| 4 | VVV/USD | 75.675 | 33.555 | +0.51% | 0.75x |
| 5 | XBT/USD | 75.026 | 48350 | -0.01% | 0.70x |
| 6 | XRP/USD | 74.375 | 0.79577 | +0.07% | 1.26x |
| 7 | SOL/USD | 64.935 | 60.07 | +0.22% | 1.77x |
| 8 | ETH/USD | 62.622 | 1541.22 | +0.18% | 0.91x |
| 9 | MON/USD | 62.298 | 0.00876 | -0.23% | 3.34x |
| 10 | HYPE/USD | 61.260 | 68.81 | +0.35% | 0.32x |
| 11 | CC/USD | 61.103 | 0.082 | -0.39% | 0.87x |
| 12 | GBP/USD | 57.251 | 1.27898 | +0.02% | 0.56x |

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

- Persisted scans: 5310; predictions: 51462; observations: 3206742.
- Matured sampled outcomes across 1/6/24/48h: 152557; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1125 (sampled only; not a success-rate estimate).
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

**Writer:** 51663946041 · **Generation:** 5310 · **Legacy run:** 51663946041
**Main quote time:** 2026-12-24T20:51:09.197851+00:00 · **Legacy report time:** 2026-12-24T20:51:35.211564+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003019 | 93.07 | -0.10% | 2.10x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 753.22 | 91.02 | +0.78% | 0.17x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD ⭐ | 0.79577 | 77.37 | +0.07% | 1.26x | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00876 | 76.16 | -0.23% | 3.34x | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |
| 5 | VVV/USD | 33.555 | 75.74 | +0.51% | 0.75x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | SOL/USD ⭐ | 60.07 | 73.74 | +0.22% | 1.77x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD | 48350 | 71.95 | -0.01% | 0.70x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | BABY/USD | 0.005047 | 65.80 | -0.51% | 0.19x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 9 | ETH/USD | 1541.22 | 62.63 | +0.18% | 0.91x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 10 | CC/USD | 0.082 | 57.90 | -0.39% | 0.87x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | HYPE/USD | 68.81 | 56.21 | +0.35% | 0.32x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | GBP/USD | 1.27898 | 52.90 | +0.02% | 0.56x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.79596 | 84.37 | +0.07% | 1.26x | 48640 | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | AKE/USD | 0.00039538 | 82.29 | +2.07% | 6.12x | 3334 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 3 | VIRTUAL/USD | 0.3236 | 74.85 | +0.50% | 1.43x | 2484 | STRONG 77/100 | HIGH 66/100 | Watch |
| 4 | SOL/USD ⭐ | 60.09 | 71.27 | +0.22% | 1.77x | 33303 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
