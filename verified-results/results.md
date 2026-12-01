# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T06:26:47.510754+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46590196466
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ecd0674fd4130040677563fe26689abd07a186ba (atomic ledger/results publication)
**Ledger generation:** 2550 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.017 | 103.308 | 94.233 | +6.74% | -1.18% | 2.81x | 11.5 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.09101 | 90.474 | 73.143 | +9.02% | +0.47% | 3.83x | 17.6 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.150239 | 77.641 | 64.132 | +2.08% | -0.30% | 8.62x | 3.3 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.2527 | 75.965 | 79.319 | +3.67% | -0.13% | 0.73x | 2.8 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LINK/USD | 9.32348 | 70.980 | 62.346 | +1.34% | -0.36% | 2.04x | 4.1 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002911 | 67.528 | 73.320 | +3.85% | -0.55% | 0.69x | 6.9 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 60291.1 | 64.805 | 63.846 | +1.26% | -0.16% | 1.18x | 0.0 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.728e-06 | 62.886 | 66.490 | +3.56% | -0.08% | 0.68x | 5.4 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SKY/USD | 0.05224 | 62.276 | 64.762 | +4.84% | -0.11% | 0.81x | 11.5 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1693.37 | 61.856 | 67.548 | +1.80% | -0.25% | 0.55x | 0.1 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.783 | 58.482 | 67.025 | +5.00% | -0.19% | 0.24x | 10.2 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SOL/USD | 73.03 | 57.850 | 59.530 | +0.74% | -0.34% | 1.00x | 1.4 | 2026-12-01T06:26:39.891606+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.233 | 26.017 | -1.18% | 2.81x |
| 2 | NEAR/USD | 79.319 | 3.2527 | -0.13% | 0.73x |
| 3 | PUMP/USD | 73.320 | 0.002911 | -0.55% | 0.69x |
| 4 | USELESS/USD | 73.143 | 0.09101 | +0.47% | 3.83x |
| 5 | ETH/USD | 67.548 | 1693.37 | -0.25% | 0.55x |
| 6 | TRUMP/USD | 67.025 | 0.783 | -0.19% | 0.24x |
| 7 | PEPE/USD | 66.490 | 3.728e-06 | -0.08% | 0.68x |
| 8 | SKY/USD | 64.762 | 0.05224 | -0.11% | 0.81x |
| 9 | ADA/USD | 64.132 | 0.150239 | -0.30% | 8.62x |
| 10 | XBT/USD | 63.846 | 60291.1 | -0.16% | 1.18x |
| 11 | LINK/USD | 62.346 | 9.32348 | -0.36% | 2.04x |
| 12 | SOL/USD | 59.530 | 73.03 | -0.34% | 1.00x |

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

- Persisted scans: 2550; predictions: 22796; observations: 1545445.
- Matured sampled outcomes across 1/6/24/48h: 60115; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46590196466 · **Generation:** 2550 · **Legacy run:** 46590196466
**Main quote time:** 2026-12-01T06:26:47.510754+00:00 · **Legacy report time:** 2026-12-01T06:27:37.942733+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.017 | 103.31 | -1.18% | 2.81x | STRONG 75/100 | VERY_HIGH 71/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.09101 | 90.47 | +0.47% | 3.83x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ADA/USD | 0.150239 | 77.64 | -0.30% | 8.62x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 3.2527 | 75.96 | -0.13% | 0.73x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 5 | LINK/USD | 9.32348 | 70.98 | -0.36% | 2.04x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | PUMP/USD | 0.002911 | 67.53 | -0.55% | 0.69x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 60291.1 | 64.81 | -0.16% | 1.18x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | PEPE/USD | 3.728e-06 | 62.89 | -0.08% | 0.68x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | SKY/USD | 0.05224 | 62.28 | -0.11% | 0.81x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | ETH/USD | 1693.37 | 61.86 | -0.25% | 0.55x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | TRUMP/USD | 0.783 | 58.48 | -0.19% | 0.24x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SOL/USD | 73.03 | 57.85 | -0.34% | 1.00x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.09113 | 83.58 | +0.47% | 3.83x | 3243 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | WLFI/USD | 0.0137 | 82.62 | +0.59% | 3.54x | 3802 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
