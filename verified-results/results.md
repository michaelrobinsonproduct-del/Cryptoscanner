# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T07:59:47.074308+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51540218711
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ef8b0f8c527356e97a4b1714170d2c3a0b9b80ce (atomic ledger/results publication)
**Ledger generation:** 5252 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.437 | 87.374 | 70.451 | +3.20% | +0.38% | 2.69x | 9.0 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.78926 | 80.997 | 68.045 | +1.94% | +0.11% | 2.24x | 1.0 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.08201 | 75.403 | 58.084 | +3.81% | +0.46% | 3.40x | 8.5 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | STRONG 93/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.002911 | 67.962 | 65.914 | +4.26% | +1.18% | 0.61x | 10.3 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.08 | 66.516 | 64.037 | +1.39% | -0.29% | 1.39x | 1.4 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 59.71 | 65.776 | 60.670 | +0.93% | +0.03% | 1.49x | 1.7 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 47760.1 | 62.184 | 66.241 | +1.61% | -0.03% | 0.61x | 0.0 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03767 | 60.305 | 64.413 | +3.38% | +0.05% | 0.56x | 2.7 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 725.93 | 60.167 | 67.106 | +2.00% | -0.13% | 0.37x | 3.7 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1551.79 | 58.963 | 66.863 | +1.79% | -0.09% | 0.26x | 1.3 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.2357 | 54.178 | 58.764 | +1.02% | -0.09% | 0.59x | 6.3 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.81283 | 52.877 | 46.228 | +1.32% | -0.04% | 1.69x | 2.8 | 2026-12-24T07:59:39.644357+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.451 | 33.437 | +0.38% | 2.69x |
| 2 | XRP/USD | 68.045 | 0.78926 | +0.11% | 2.24x |
| 3 | ZEC/USD | 67.106 | 725.93 | -0.13% | 0.37x |
| 4 | ETH/USD | 66.863 | 1551.79 | -0.09% | 0.26x |
| 5 | XBT/USD | 66.241 | 47760.1 | -0.03% | 0.61x |
| 6 | PUMP/USD | 65.914 | 0.002911 | +1.18% | 0.61x |
| 7 | NIGHT/USD | 64.413 | 0.03767 | +0.05% | 0.56x |
| 8 | HYPE/USD | 64.037 | 69.08 | -0.29% | 1.39x |
| 9 | SOL/USD | 60.670 | 59.71 | +0.03% | 1.49x |
| 10 | NEAR/USD | 58.764 | 2.2357 | -0.09% | 0.59x |
| 11 | CC/USD | 58.084 | 0.08201 | +0.46% | 3.40x |
| 12 | LINK/USD | 46.228 | 7.81283 | -0.04% | 1.69x |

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

- Persisted scans: 5252; predictions: 50766; observations: 3171769.
- Matured sampled outcomes across 1/6/24/48h: 149875; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51540218711 · **Generation:** 5252 · **Legacy run:** 51540218711
**Main quote time:** 2026-12-24T07:59:47.074308+00:00 · **Legacy report time:** 2026-12-24T08:00:25.153062+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.437 | 87.37 | +0.38% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.78926 | 81.00 | +0.11% | 2.24x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.08201 | 75.40 | +0.46% | 3.40x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 4 | PUMP/USD | 0.002911 | 67.96 | +1.18% | 0.61x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 69.08 | 66.52 | -0.29% | 1.39x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 59.71 | 65.78 | +0.03% | 1.49x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 47760.1 | 62.18 | -0.03% | 0.61x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | NIGHT/USD | 0.03767 | 60.30 | +0.05% | 0.56x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 725.93 | 60.17 | -0.13% | 0.37x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1551.79 | 58.96 | -0.09% | 0.26x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NEAR/USD | 2.2357 | 54.18 | -0.09% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.81283 | 52.88 | -0.04% | 1.69x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.509 | 83.00 | +0.46% | 2.23x | 9073 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.7892 | 81.24 | +0.08% | 2.53x | 21161 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | MON/USD | 0.00863 | 74.47 | +0.47% | 4.61x | 5370 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 4 | UNI/USD | 4.4794 | 68.85 | +0.25% | 27.34x | 3619 | STRONG 89/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
