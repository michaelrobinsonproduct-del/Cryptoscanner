# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T01:25:18.304887+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51481316284
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 10bc6460c13c3335a33289c3d9673c8722c5ef0c (atomic ledger/results publication)
**Ledger generation:** 5218 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 169.717 | 70.475 | 56.796 | +0.56% | +0.59% | 2.07x | 4.3 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.73299 | 56.703 | 40.440 | +0.29% | +0.25% | 7.76x | 3.2 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | AAVE/USD | 92.68 | 55.433 | 38.592 | +0.50% | +0.37% | 2.62x | 5.4 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.896e-06 | 52.582 | 41.402 | +0.28% | +0.36% | 1.94x | 2.6 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.16204 | 51.660 | 35.542 | +0.28% | +0.22% | 3.44x | 9.9 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.11706 | 48.002 | 31.115 | +0.84% | +0.38% | 2.92x | 21.4 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4502 | 44.402 | 41.966 | +1.26% | -0.13% | 1.31x | 6.2 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02287 | 19.313 | 23.106 | +0.31% | -0.04% | 0.64x | 21.9 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | Q/USD | 0.025872 | 16.767 | 20.520 | +0.48% | +0.55% | 0.35x | 28.6 | 2026-12-24T01:25:14.796863+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 56.796 | 169.717 | +0.59% | 2.07x |
| 2 | PEARL/USD | 41.966 | 1.4502 | -0.13% | 1.31x |
| 3 | PEPE/USD | 41.402 | 3.896e-06 | +0.36% | 1.94x |
| 4 | LINK/USD | 40.440 | 7.73299 | +0.25% | 7.76x |
| 5 | AAVE/USD | 38.592 | 92.68 | +0.37% | 2.62x |
| 6 | ONDO/USD | 35.542 | 0.16204 | +0.22% | 3.44x |
| 7 | USELESS/USD | 31.115 | 0.11706 | +0.38% | 2.92x |
| 8 | KAS/USD | 23.106 | 0.02287 | -0.04% | 0.64x |
| 9 | Q/USD | 20.520 | 0.025872 | +0.55% | 0.35x |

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

- Persisted scans: 5218; predictions: 50394; observations: 3151282.
- Matured sampled outcomes across 1/6/24/48h: 148809; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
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

**Writer:** 51481316284 · **Generation:** 5218 · **Legacy run:** 51481316284
**Main quote time:** 2026-12-24T01:25:18.304887+00:00 · **Legacy report time:** 2026-12-24T01:26:17.786961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 169.717 | 70.48 | +0.59% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.73299 | 56.70 | +0.25% | 7.76x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 92.68 | 55.43 | +0.37% | 2.62x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.896e-06 | 52.58 | +0.36% | 1.94x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 5 | ONDO/USD ⭐ | 0.16204 | 51.66 | +0.22% | 3.44x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | USELESS/USD ⭐ | 0.11706 | 48.00 | +0.38% | 2.92x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 7 | PEARL/USD | 1.4502 | 44.40 | -0.13% | 1.31x | WEAK 42/100 | HIGH 66/100 | Watch |
| 8 | KAS/USD | 0.02287 | 19.31 | -0.04% | 0.64x | WEAK 5/100 | EXTREME 93/100 | Do nothing |
| 9 | Q/USD | 0.025872 | 16.77 | +0.55% | 0.35x | WEAK 28/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 169.717 | 56.86 | +0.59% | 2.07x | 9947 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1527.1 | 55.97 | +0.09% | 1.46x | 44028 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 7.73299 | 52.49 | +0.25% | 7.76x | 3740 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD ⭐ | 92.68 | 44.43 | +0.37% | 2.62x | 3749 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 3.896e-06 | 41.38 | +0.36% | 1.94x | 3704 | STRONG 76/100 | HIGH 55/100 | Consider small entry |
| 6 | ONDO/USD ⭐ | 0.162 | 40.24 | +0.22% | 3.44x | 8184 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 7 | USELESS/USD ⭐ | 0.11662 | 39.86 | +0.38% | 2.92x | 3684 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TAO/USD, LINK/USD, AAVE/USD, PEPE/USD, ONDO/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
