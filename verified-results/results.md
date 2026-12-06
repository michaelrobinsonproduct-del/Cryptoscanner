# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T05:58:42.868841+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47614907459
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 892a52206f73fb66c65fee6e5ac66212cfb96771 (atomic ledger/results publication)
**Ledger generation:** 3205 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1387.43 | 78.943 | 86.351 | +4.48% | +0.13% | 0.20x | 0.1 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 259.14 | 78.466 | 82.028 | +4.69% | +0.44% | 0.42x | 11.6 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SOL/USD | 58.75 | 74.653 | 81.381 | +3.89% | +0.32% | 0.17x | 1.7 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XBT/USD | 43957.2 | 70.598 | 70.109 | +2.16% | +0.14% | 0.98x | 0.0 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BCH/USD | 162.69 | 67.667 | 63.016 | +3.06% | -0.14% | 1.53x | 6.2 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.35471 | 67.368 | 60.512 | +1.15% | +0.05% | 1.66x | 5.1 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | BNB/USD | 437.38 | 65.564 | 70.812 | +2.97% | -0.03% | 0.49x | 2.1 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0454582 | 65.141 | 69.935 | +2.17% | +0.41% | 0.32x | 0.6 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.077e-06 | 61.907 | 65.781 | +2.36% | -1.00% | 1.11x | 3.3 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TRX/USD | 0.257174 | 59.517 | 59.023 | +0.96% | +0.00% | 1.05x | 0.0 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEAQ/USD | 0.02018 | 58.438 | 68.499 | +6.94% | -0.20% | 0.09x | 14.9 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | LTC/USD | 32.61 | 58.066 | 61.500 | +1.15% | -0.24% | 0.78x | 3.1 | 2026-12-06T05:58:34.191148+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 86.351 | 1387.43 | +0.13% | 0.20x |
| 2 | XMR/USD | 82.028 | 259.14 | +0.44% | 0.42x |
| 3 | SOL/USD | 81.381 | 58.75 | +0.32% | 0.17x |
| 4 | BNB/USD | 70.812 | 437.38 | -0.03% | 0.49x |
| 5 | XBT/USD | 70.109 | 43957.2 | +0.14% | 0.98x |
| 6 | XDG/USD | 69.935 | 0.0454582 | +0.41% | 0.32x |
| 7 | PEAQ/USD | 68.499 | 0.02018 | -0.20% | 0.09x |
| 8 | PEPE/USD | 65.781 | 3.077e-06 | -1.00% | 1.11x |
| 9 | BCH/USD | 63.016 | 162.69 | -0.14% | 1.53x |
| 10 | LTC/USD | 61.500 | 32.61 | -0.24% | 0.78x |
| 11 | LINK/USD | 60.512 | 7.35471 | +0.05% | 1.66x |
| 12 | TRX/USD | 59.023 | 0.257174 | +0.00% | 1.05x |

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

- Persisted scans: 3205; predictions: 29421; observations: 1943781.
- Matured sampled outcomes across 1/6/24/48h: 82352; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 488 (sampled only; not a success-rate estimate).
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

**Writer:** 47614907459 · **Generation:** 3205 · **Legacy run:** 47614907459
**Main quote time:** 2026-12-06T05:58:42.868841+00:00 · **Legacy report time:** 2026-12-06T05:59:18.805549+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1387.43 | 78.94 | +0.13% | 0.20x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD | 259.14 | 78.47 | +0.44% | 0.42x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 3 | SOL/USD | 58.75 | 74.65 | +0.32% | 0.17x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | XBT/USD | 43957.2 | 70.60 | +0.14% | 0.98x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | BCH/USD | 162.69 | 67.67 | -0.14% | 1.53x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD | 7.35471 | 67.37 | +0.05% | 1.66x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 7 | BNB/USD | 437.38 | 65.56 | -0.03% | 0.49x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | XDG/USD | 0.0454582 | 65.14 | +0.41% | 0.32x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.077e-06 | 61.91 | -1.00% | 1.11x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | TRX/USD | 0.257174 | 59.52 | +0.00% | 1.05x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | PEAQ/USD | 0.02018 | 58.44 | -0.20% | 0.09x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 12 | LTC/USD | 32.61 | 58.07 | -0.24% | 0.78x | WEAK 34/100 | HIGH 68/100 | Do nothing |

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
