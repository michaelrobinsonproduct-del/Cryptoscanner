# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T04:47:41.826464+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50581863876
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e4f4ca6e81ddeee45facc951acbfcea1f8a460ed (atomic ledger/results publication)
**Ledger generation:** 4749 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.506 | 57.754 | 66.498 | +3.26% | -0.58% | 0.42x | 8.8 | 2026-12-20T04:47:37.240537+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | STRK/USD | 0.04609 | 54.798 | 54.879 | +3.62% | +0.11% | 0.94x | 19.6 | 2026-12-20T04:47:37.240537+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5007 | 51.136 | 50.219 | +2.61% | +0.20% | 0.99x | 8.7 | 2026-12-20T04:47:37.240537+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ARB/USD | 0.113 | 43.575 | 46.965 | +2.45% | +0.18% | 0.57x | 8.8 | 2026-12-20T04:47:37.240537+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1558 | 35.322 | 37.219 | +1.30% | +0.65% | 0.49x | 6.4 | 2026-12-20T04:47:37.240537+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6035 | 24.656 | 28.706 | +0.52% | +0.37% | 0.41x | 13.3 | 2026-12-20T04:47:37.240537+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 66.498 | 29.506 | -0.58% | 0.42x |
| 2 | STRK/USD | 54.879 | 0.04609 | +0.11% | 0.94x |
| 3 | PEARL/USD | 50.219 | 1.5007 | +0.20% | 0.99x |
| 4 | ARB/USD | 46.965 | 0.113 | +0.18% | 0.57x |
| 5 | PONS/USD | 37.219 | 0.1558 | +0.65% | 0.49x |
| 6 | PROS/USD | 28.706 | 0.6035 | +0.37% | 0.41x |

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

- Persisted scans: 4749; predictions: 46733; observations: 2869609.
- Matured sampled outcomes across 1/6/24/48h: 137975; gap abstentions: 45337. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50581863876 · **Generation:** 4749 · **Legacy run:** 50581863876
**Main quote time:** 2026-12-20T04:47:41.826464+00:00 · **Legacy report time:** 2026-12-20T04:48:19.306265+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.506 | 57.75 | -0.58% | 0.42x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | STRK/USD | 0.04609 | 54.80 | +0.11% | 0.94x | WEAK 42/100 | HIGH 68/100 | Watch |
| 3 | PEARL/USD | 1.5007 | 51.14 | +0.20% | 0.99x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 4 | ARB/USD | 0.113 | 43.58 | +0.18% | 0.57x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |
| 5 | PONS/USD | 0.1558 | 35.32 | +0.65% | 0.49x | MODERATE 48/100 | VERY_HIGH 82/100 | Watch |
| 6 | PROS/USD | 0.6035 | 24.66 | +0.37% | 0.41x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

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
