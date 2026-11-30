# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T02:34:22.322598+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46341198847
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 349d1e4195249af95e0b56f2d43e42a6543718ee (atomic ledger/results publication)
**Ledger generation:** 2385 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 71.58 | 67.501 | 56.854 | +0.36% | +0.25% | 1.94x | 1.4 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 765.93 | 61.082 | 65.360 | +2.07% | +0.04% | 0.55x | 8.2 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.539e-06 | 58.299 | 59.275 | +1.96% | +0.54% | 0.63x | 2.8 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 411.03 | 57.322 | 60.040 | +0.81% | +0.77% | 0.34x | 1.2 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 60155.5 | 57.257 | 57.344 | +0.34% | +0.22% | 0.88x | 0.0 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1662.75 | 55.287 | 58.443 | +0.50% | +0.34% | 0.51x | 0.1 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SPACE/USD | 0.005473 | 53.907 | 34.773 | +1.13% | +0.83% | 5.50x | 9.1 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.05463 | 53.434 | 63.593 | +5.34% | -0.44% | 0.20x | 11.0 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.9698 | 51.388 | 55.856 | +0.53% | +0.20% | 0.45x | 5.7 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | QNT/USD | 137.54 | 49.974 | 42.229 | +1.10% | +0.87% | 1.34x | 7.3 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AVAX/USD | 6.404 | 48.390 | 42.017 | +0.28% | +0.44% | 1.42x | 1.6 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SENT/USD | 0.024552 | 47.617 | 48.035 | +2.92% | +0.36% | 0.78x | 6.9 | 2026-11-30T02:34:14.643571+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 65.360 | 765.93 | +0.04% | 0.55x |
| 2 | ZAMA/USD | 63.593 | 0.05463 | -0.44% | 0.20x |
| 3 | XMR/USD | 60.040 | 411.03 | +0.77% | 0.34x |
| 4 | PEPE/USD | 59.275 | 3.539e-06 | +0.54% | 0.63x |
| 5 | ETH/USD | 58.443 | 1662.75 | +0.34% | 0.51x |
| 6 | XBT/USD | 57.344 | 60155.5 | +0.22% | 0.88x |
| 7 | SOL/USD | 56.854 | 71.58 | +0.25% | 1.94x |
| 8 | NEAR/USD | 55.856 | 2.9698 | +0.20% | 0.45x |
| 9 | SENT/USD | 48.035 | 0.024552 | +0.36% | 0.78x |
| 10 | QNT/USD | 42.229 | 137.54 | +0.87% | 1.34x |
| 11 | AVAX/USD | 42.017 | 6.404 | +0.44% | 1.42x |
| 12 | SPACE/USD | 34.773 | 0.005473 | +0.83% | 5.50x |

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

- Persisted scans: 2385; predictions: 20969; observations: 1444879.
- Matured sampled outcomes across 1/6/24/48h: 53805; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46341198847 · **Generation:** 2385 · **Legacy run:** 46341198847
**Main quote time:** 2026-11-30T02:34:22.322598+00:00 · **Legacy report time:** 2026-11-30T02:35:26.518592+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 71.58 | 67.50 | +0.25% | 1.94x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 765.93 | 61.08 | +0.04% | 0.55x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEPE/USD | 3.539e-06 | 58.30 | +0.54% | 0.63x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 411.03 | 57.32 | +0.77% | 0.34x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD ⭐ | 60155.5 | 57.26 | +0.22% | 0.88x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD ⭐ | 1662.75 | 55.29 | +0.34% | 0.51x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | SPACE/USD | 0.005473 | 53.91 | +0.83% | 5.50x | STRONG 82/100 | HIGH 67/100 | Watch |
| 8 | ZAMA/USD | 0.05463 | 53.43 | -0.44% | 0.20x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 9 | NEAR/USD | 2.9698 | 51.39 | +0.20% | 0.45x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | QNT/USD ⭐ | 137.54 | 49.97 | +0.87% | 1.34x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | AVAX/USD ⭐ | 6.404 | 48.39 | +0.44% | 1.42x | STRONG 79/100 | HIGH 55/100 | Watch |
| 12 | SENT/USD | 0.024552 | 47.62 | +0.36% | 0.78x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 71.61 | 63.48 | +0.46% | 3.21x | 38379 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1663.86 | 61.87 | +0.57% | 1.38x | 41014 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD | 0.9395 | 61.82 | +0.50% | 3.84x | 21191 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 60179.6 | 58.89 | +0.38% | 1.32x | 146780 | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD ⭐ | 137.68 | 52.36 | +0.85% | 4.35x | 6565 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | AVAX/USD ⭐ | 6.402 | 48.27 | +0.57% | 2.58x | 4307 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SOL/USD, XBT/USD, ETH/USD, QNT/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
