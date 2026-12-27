# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T15:57:29.324976+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52131680663
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3161b826c793d6d9e4e948184eceb38ba327d5ed (atomic ledger/results publication)
**Ledger generation:** 5585 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.67 | 78.432 | 62.937 | +1.25% | +0.10% | 4.08x | 1.6 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 49882.2 | 64.797 | 63.284 | +1.18% | +0.05% | 1.13x | 0.0 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1597.71 | 63.010 | 63.658 | +1.24% | +0.18% | 0.85x | 0.1 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71756 | 62.627 | 58.789 | +4.13% | +0.88% | 0.94x | 26.7 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5731 | 59.493 | 45.538 | +0.51% | -0.21% | 5.37x | 1.7 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 810.68 | 58.483 | 61.070 | +0.88% | +0.04% | 0.72x | 0.1 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 4.641 | 58.238 | 56.451 | +2.13% | +0.49% | 0.93x | 6.5 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SHIB/USD | 3.202e-06 | 54.151 | 37.429 | +1.04% | +0.34% | 3.83x | 3.1 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | LTC/USD | 42.71 | 53.094 | 53.438 | +1.26% | +0.16% | 0.88x | 2.3 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XMR/USD | 391.53 | 48.804 | 54.754 | +0.62% | -0.16% | 0.49x | 9.2 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PUMP/USD | 0.003207 | 48.214 | 46.529 | +2.49% | -0.12% | 1.23x | 9.4 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.03913 | 44.581 | 52.576 | +2.06% | +0.10% | 0.15x | 5.1 | 2026-12-27T15:57:21.630412+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 63.658 | 1597.71 | +0.18% | 0.85x |
| 2 | XBT/USD | 63.284 | 49882.2 | +0.05% | 1.13x |
| 3 | SOL/USD | 62.937 | 60.67 | +0.10% | 4.08x |
| 4 | ZEC/USD | 61.070 | 810.68 | +0.04% | 0.72x |
| 5 | DGAI/USD | 58.789 | 0.71756 | +0.88% | 0.94x |
| 6 | UNI/USD | 56.451 | 4.641 | +0.49% | 0.93x |
| 7 | XMR/USD | 54.754 | 391.53 | -0.16% | 0.49x |
| 8 | LTC/USD | 53.438 | 42.71 | +0.16% | 0.88x |
| 9 | NIGHT/USD | 52.576 | 0.03913 | +0.10% | 0.15x |
| 10 | PUMP/USD | 46.529 | 0.003207 | -0.12% | 1.23x |
| 11 | SUI/USD | 45.538 | 0.5731 | -0.21% | 5.37x |
| 12 | SHIB/USD | 37.429 | 3.202e-06 | +0.34% | 3.83x |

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

- Persisted scans: 5585; predictions: 53892; observations: 3372635.
- Matured sampled outcomes across 1/6/24/48h: 163441; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52131680663 · **Generation:** 5585 · **Legacy run:** 52131680663
**Main quote time:** 2026-12-27T15:57:29.324976+00:00 · **Legacy report time:** 2026-12-27T15:58:01.194467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.67 | 78.43 | +0.10% | 4.08x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 49882.2 | 64.80 | +0.05% | 1.13x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1597.71 | 63.01 | +0.18% | 0.85x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD | 0.71756 | 62.63 | +0.88% | 0.94x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 5 | SUI/USD | 0.5731 | 59.49 | -0.21% | 5.37x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 810.68 | 58.48 | +0.04% | 0.72x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 4.641 | 58.24 | +0.49% | 0.93x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 8 | SHIB/USD | 3.202e-06 | 54.15 | +0.34% | 3.83x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | LTC/USD | 42.71 | 53.09 | +0.16% | 0.88x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 10 | XMR/USD | 391.53 | 48.80 | -0.16% | 0.49x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PUMP/USD | 0.003207 | 48.21 | -0.12% | 1.23x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | NIGHT/USD | 0.03913 | 44.58 | +0.10% | 0.15x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.66 | 71.82 | +0.10% | 4.08x | 22705 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
