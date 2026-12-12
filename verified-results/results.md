# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T17:35:46.263630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49004062792
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 079a6b01ed12d1174bf740d0fdbdf75658f50cf3 (atomic ledger/results publication)
**Ledger generation:** 3923 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.83691 | 83.670 | 84.501 | +8.97% | -0.02% | 0.93x | 10.4 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78422 | 80.068 | 64.097 | +1.31% | +0.19% | 2.67x | 0.1 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZBCN/USD | 0.001405 | 79.886 | 60.941 | +6.36% | +0.79% | 26.24x | 28.5 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | FLR/USD | 0.004313 | 77.530 | 69.517 | +7.48% | +0.35% | 1.63x | 13.9 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | LTC/USD | 39.83 | 77.141 | 73.673 | +3.03% | +0.78% | 0.95x | 5.0 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1464.46 | 76.317 | 62.532 | +1.08% | +0.08% | 2.34x | 0.1 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEC/USD | 727.49 | 72.844 | 63.445 | +1.47% | -0.29% | 2.09x | 3.7 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 47925.8 | 72.133 | 69.802 | +2.12% | +0.12% | 1.18x | 0.0 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TRX/USD | 0.27193 | 62.636 | 47.947 | +1.60% | -0.05% | 2.50x | 0.7 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TAO/USD | 147.4184 | 57.943 | 46.111 | +0.48% | -0.09% | 2.23x | 3.0 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 57.76 | 56.182 | 59.877 | +0.82% | -0.05% | 0.66x | 1.7 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 88.86 | 55.020 | 39.118 | +0.46% | +0.18% | 5.45x | 5.6 | 2026-12-12T17:35:39.400131+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 84.501 | 0.83691 | -0.02% | 0.93x |
| 2 | LTC/USD | 73.673 | 39.83 | +0.78% | 0.95x |
| 3 | XBT/USD | 69.802 | 47925.8 | +0.12% | 1.18x |
| 4 | FLR/USD | 69.517 | 0.004313 | +0.35% | 1.63x |
| 5 | XRP/USD | 64.097 | 0.78422 | +0.19% | 2.67x |
| 6 | ZEC/USD | 63.445 | 727.49 | -0.29% | 2.09x |
| 7 | ETH/USD | 62.532 | 1464.46 | +0.08% | 2.34x |
| 8 | ZBCN/USD | 60.941 | 0.001405 | +0.79% | 26.24x |
| 9 | SOL/USD | 59.877 | 57.76 | -0.05% | 0.66x |
| 10 | TRX/USD | 47.947 | 0.27193 | -0.05% | 2.50x |
| 11 | TAO/USD | 46.111 | 147.4184 | -0.09% | 2.23x |
| 12 | AAVE/USD | 39.118 | 88.86 | +0.18% | 5.45x |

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

- Persisted scans: 3923; predictions: 37313; observations: 2374008.
- Matured sampled outcomes across 1/6/24/48h: 108305; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 845 (sampled only; not a success-rate estimate).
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

**Writer:** 49004062792 · **Generation:** 3923 · **Legacy run:** 49004062792
**Main quote time:** 2026-12-12T17:35:46.263630+00:00 · **Legacy report time:** 2026-12-12T17:36:20.220009+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.83691 | 83.67 | -0.02% | 0.93x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78422 | 80.07 | +0.19% | 2.67x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ZBCN/USD ⭐ | 0.001405 | 79.89 | +0.79% | 26.24x | STRONG 95/100 | VERY_HIGH 79/100 | Watch |
| 4 | FLR/USD ⭐ | 0.004313 | 77.53 | +0.35% | 1.63x | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 5 | LTC/USD | 39.83 | 77.14 | +0.78% | 0.95x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD ⭐ | 1464.46 | 76.32 | +0.08% | 2.34x | STRONG 93/100 | HIGH 55/100 | Watch |
| 7 | ZEC/USD | 727.49 | 72.84 | -0.29% | 2.09x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD ⭐ | 47925.8 | 72.13 | +0.12% | 1.18x | STRONG 71/100 | HIGH 62/100 | Watch |
| 9 | TRX/USD | 0.27193 | 62.64 | -0.05% | 2.50x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 10 | TAO/USD | 147.4184 | 57.94 | -0.09% | 2.23x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 57.76 | 56.18 | -0.05% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AAVE/USD | 88.86 | 55.02 | +0.18% | 5.45x | STRONG 73/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47911.5 | 78.03 | +0.12% | 1.18x | 125746 | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78438 | 74.95 | +0.19% | 2.67x | 17659 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | ZBCN/USD ⭐ | 0.001405 | 71.65 | +0.79% | 26.24x | 1545 | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 4 | ETH/USD ⭐ | 1464.2 | 70.21 | +0.08% | 2.34x | 28208 | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | FLR/USD ⭐ | 0.004313 | 69.75 | +0.35% | 1.63x | 2077 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 6 | BNB/USD | 450.83 | 52.99 | +0.09% | 1.16x | 2627 | MODERATE 51/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XRP/USD, ZBCN/USD, FLR/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
