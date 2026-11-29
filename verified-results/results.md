# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T03:27:55.597671+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46220217316
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9164f1cac3b4173a561b9229790b8b8ebc8b2996 (atomic ledger/results publication)
**Ledger generation:** 2245 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05591 | 95.763 | 93.726 | +6.17% | -1.56% | 1.98x | 9.0 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 726.16 | 71.051 | 59.267 | +0.96% | -0.64% | 3.46x | 5.0 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.29069 | 61.954 | 42.502 | +1.55% | +0.89% | 2.57x | 8.6 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 4 | FUN/USD | 0.01044 | 45.942 | 44.387 | +3.26% | +0.29% | 1.01x | 19.2 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.06753 | 45.234 | 44.691 | +3.21% | +0.04% | 1.03x | 17.8 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | LINK/USD | 9.09205 | 43.871 | 44.381 | +0.58% | +0.04% | 0.93x | 2.3 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.761 | 37.533 | 40.009 | +0.79% | -0.26% | 0.88x | 13.2 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | BCH/USD | 212.59 | 33.382 | 40.711 | +0.55% | +0.25% | 0.14x | 3.8 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | GALA/USD | 0.001374 | 28.618 | 26.029 | +0.37% | -1.01% | 1.77x | 14.7 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | TEL/USD | 0.002324 | 8.215 | 21.564 | +1.09% | -0.86% | 0.09x | 34.5 | 2026-11-29T03:27:48.503028+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.726 | 0.05591 | -1.56% | 1.98x |
| 2 | ZEC/USD | 59.267 | 726.16 | -0.64% | 3.46x |
| 3 | SYRUP/USD | 44.691 | 0.06753 | +0.04% | 1.03x |
| 4 | FUN/USD | 44.387 | 0.01044 | +0.29% | 1.01x |
| 5 | LINK/USD | 44.381 | 9.09205 | +0.04% | 0.93x |
| 6 | ONDO/USD | 42.502 | 0.29069 | +0.89% | 2.57x |
| 7 | BCH/USD | 40.711 | 212.59 | +0.25% | 0.14x |
| 8 | TRUMP/USD | 40.009 | 0.761 | -0.26% | 0.88x |
| 9 | GALA/USD | 26.029 | 0.001374 | -1.01% | 1.77x |
| 10 | TEL/USD | 21.564 | 0.002324 | -0.86% | 0.09x |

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

- Persisted scans: 2245; predictions: 19733; observations: 1359628.
- Matured sampled outcomes across 1/6/24/48h: 48977; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46220217316 · **Generation:** 2245 · **Legacy run:** 46220217316
**Main quote time:** 2026-11-29T03:27:55.597671+00:00 · **Legacy report time:** 2026-11-29T03:28:34.949916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05591 | 95.76 | -1.56% | 1.98x | MODERATE 68/100 | HIGH 65/100 | Do nothing |
| 2 | ZEC/USD | 726.16 | 71.05 | -0.64% | 3.46x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.29069 | 61.95 | +0.89% | 2.57x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 4 | FUN/USD ⭐ | 0.01044 | 45.94 | +0.29% | 1.01x | MODERATE 63/100 | VERY_HIGH 80/100 | Watch |
| 5 | SYRUP/USD | 0.06753 | 45.23 | +0.04% | 1.03x | WEAK 43/100 | VERY_HIGH 80/100 | Watch |
| 6 | LINK/USD | 9.09205 | 43.87 | +0.04% | 0.93x | WEAK 42/100 | HIGH 62/100 | Watch |
| 7 | TRUMP/USD | 0.761 | 37.53 | -0.26% | 0.88x | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | BCH/USD | 212.59 | 33.38 | +0.25% | 0.14x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | GALA/USD | 0.001374 | 28.62 | -1.01% | 1.77x | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | TEL/USD | 0.002324 | 8.21 | -0.86% | 0.09x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.01044 | 62.75 | +0.29% | 1.01x | 3450 | STRONG 71/100 | VERY_HIGH 80/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.29102 | 54.51 | +0.89% | 2.57x | 4598 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 3 | PEPE/USD | 3.38e-06 | 48.42 | +0.24% | 62.06x | 4939 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ONDO/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
