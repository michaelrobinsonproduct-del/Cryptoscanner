# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T19:19:53.285608+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52821202232
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bfea3ea41671e9fb50c23d416505d821f09d4414 (atomic ledger/results publication)
**Ledger generation:** 5974 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09591 | 110.581 | 97.393 | +7.07% | -0.36% | 2.93x | 5.2 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4454 | 105.514 | 97.751 | +7.28% | +0.84% | 1.36x | 4.5 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 940.43 | 90.296 | 97.979 | +8.74% | +0.18% | 0.14x | 4.0 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04208 | 90.004 | 73.218 | +3.11% | +0.36% | 6.51x | 7.1 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PENGU/USD | 0.00343 | 87.925 | 75.536 | +4.67% | -0.52% | 3.43x | 5.8 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 4.7145 | 79.248 | 83.372 | +4.46% | +0.25% | 0.46x | 5.7 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AAVE/USD | 92.01 | 65.057 | 50.599 | +1.58% | -0.11% | 7.13x | 4.3 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1556.16 | 58.987 | 63.779 | +1.30% | +0.01% | 0.52x | 0.6 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 48279.8 | 54.722 | 58.733 | +0.53% | +0.01% | 0.59x | 0.0 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.81e-06 | 54.199 | 45.230 | +1.11% | +0.18% | 1.80x | 2.6 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BCH/USD | 179.78 | 49.755 | 35.615 | +0.52% | -0.17% | 6.17x | 4.5 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.43 | 47.500 | 47.792 | +2.09% | +0.01% | 0.96x | 5.6 | 2026-12-30T19:19:45.385539+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.979 | 940.43 | +0.18% | 0.14x |
| 2 | NEAR/USD | 97.751 | 2.4454 | +0.84% | 1.36x |
| 3 | CC/USD | 97.393 | 0.09591 | -0.36% | 2.93x |
| 4 | UNI/USD | 83.372 | 4.7145 | +0.25% | 0.46x |
| 5 | PENGU/USD | 75.536 | 0.00343 | -0.52% | 3.43x |
| 6 | NIGHT/USD | 73.218 | 0.04208 | +0.36% | 6.51x |
| 7 | ETH/USD | 63.779 | 1556.16 | +0.01% | 0.52x |
| 8 | XBT/USD | 58.733 | 48279.8 | +0.01% | 0.59x |
| 9 | AAVE/USD | 50.599 | 92.01 | -0.11% | 7.13x |
| 10 | PEARL/USD | 47.792 | 1.43 | +0.01% | 0.96x |
| 11 | PEPE/USD | 45.230 | 3.81e-06 | +0.18% | 1.80x |
| 12 | BCH/USD | 35.615 | 179.78 | -0.17% | 6.17x |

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

- Persisted scans: 5974; predictions: 57718; observations: 3607790.
- Matured sampled outcomes across 1/6/24/48h: 176276; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1173 (sampled only; not a success-rate estimate).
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

**Writer:** 52821202232 · **Generation:** 5974 · **Legacy run:** 52821202232
**Main quote time:** 2026-12-30T19:19:53.285608+00:00 · **Legacy report time:** 2026-12-30T19:20:28.139277+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09591 | 110.58 | -0.36% | 2.93x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.4454 | 105.51 | +0.84% | 1.36x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 940.43 | 90.30 | +0.18% | 0.14x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.04208 | 90.00 | +0.36% | 6.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PENGU/USD ⭐ | 0.00343 | 87.92 | -0.52% | 3.43x | STRONG 84/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD ⭐ | 4.7145 | 79.25 | +0.25% | 0.46x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 7 | AAVE/USD | 92.01 | 65.06 | -0.11% | 7.13x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1556.16 | 58.99 | +0.01% | 0.52x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 48279.8 | 54.72 | +0.01% | 0.59x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.81e-06 | 54.20 | +0.18% | 1.80x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 11 | BCH/USD | 179.78 | 49.76 | -0.17% | 6.17x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 12 | PEARL/USD | 1.43 | 47.50 | +0.01% | 0.96x | WEAK 44/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7098 | 96.57 | +0.08% | 1.68x | 7188 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003433 | 91.14 | +0.12% | 3.43x | 9244 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
