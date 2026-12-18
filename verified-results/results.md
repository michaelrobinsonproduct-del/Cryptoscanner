# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T02:26:24.123155+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50208457624
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a205a8bb29bbebb95176ab349c955cf0f20428e (atomic ledger/results publication)
**Ledger generation:** 4547 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.128727 | 74.691 | 62.539 | +1.39% | -0.57% | 10.06x | 4.4 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.7638 | 69.503 | 57.215 | +0.33% | -0.54% | 6.83x | 0.1 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CAP/USD | 0.094354 | 66.185 | 66.733 | +2.81% | +0.29% | 0.80x | 5.5 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2269 | 65.139 | 56.568 | +2.53% | -0.79% | 2.25x | 8.8 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.563 | 63.154 | 60.385 | +0.90% | -0.78% | 1.67x | 1.8 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5799 | 61.807 | 50.074 | +1.81% | -0.65% | 3.42x | 5.2 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1165 | 61.233 | 56.772 | +0.87% | -2.11% | 3.09x | 8.6 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.51237 | 54.195 | 59.244 | +0.85% | -0.77% | 0.88x | 3.4 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.2379 | 52.934 | 55.532 | +0.36% | -0.57% | 1.03x | 4.0 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ICP/USD | 1.461 | 49.431 | 42.993 | +1.32% | -0.68% | 1.98x | 6.8 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | INJ/USD | 4.752 | 47.209 | 37.209 | +0.25% | -1.00% | 5.16x | 6.3 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.0353 | 44.067 | 50.038 | +0.86% | -1.04% | 0.92x | 5.7 | 2026-12-18T02:26:15.279219+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 66.733 | 0.094354 | +0.29% | 0.80x |
| 2 | ADA/USD | 62.539 | 0.128727 | -0.57% | 10.06x |
| 3 | SUI/USD | 60.385 | 0.563 | -0.78% | 1.67x |
| 4 | LINK/USD | 59.244 | 7.51237 | -0.77% | 0.88x |
| 5 | XRP/USD | 57.215 | 0.7638 | -0.54% | 6.83x |
| 6 | ENA/USD | 56.772 | 0.1165 | -2.11% | 3.09x |
| 7 | WLD/USD | 56.568 | 0.2269 | -0.79% | 2.25x |
| 8 | NEAR/USD | 55.532 | 2.2379 | -0.57% | 1.03x |
| 9 | DOT/USD | 50.074 | 0.5799 | -0.65% | 3.42x |
| 10 | NIGHT/USD | 50.038 | 0.0353 | -1.04% | 0.92x |
| 11 | ICP/USD | 42.993 | 1.461 | -0.68% | 1.98x |
| 12 | INJ/USD | 37.209 | 4.752 | -1.00% | 5.16x |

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

- Persisted scans: 4547; predictions: 44436; observations: 2748152.
- Matured sampled outcomes across 1/6/24/48h: 132359; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50208457624 · **Generation:** 4547 · **Legacy run:** 50208457624
**Main quote time:** 2026-12-18T02:26:24.123155+00:00 · **Legacy report time:** 2026-12-18T02:26:56.467469+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.128727 | 74.69 | -0.57% | 10.06x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.7638 | 69.50 | -0.54% | 6.83x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | CAP/USD | 0.094354 | 66.18 | +0.29% | 0.80x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | WLD/USD | 0.2269 | 65.14 | -0.79% | 2.25x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.563 | 63.15 | -0.78% | 1.67x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD | 0.5799 | 61.81 | -0.65% | 3.42x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD | 0.1165 | 61.23 | -2.11% | 3.09x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 8 | LINK/USD | 7.51237 | 54.20 | -0.77% | 0.88x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | NEAR/USD | 2.2379 | 52.93 | -0.57% | 1.03x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | ICP/USD | 1.461 | 49.43 | -0.68% | 1.98x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | INJ/USD | 4.752 | 47.21 | -1.00% | 5.16x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 12 | NIGHT/USD | 0.0353 | 44.07 | -1.04% | 0.92x | WEAK 27/100 | VERY_HIGH 72/100 | Do nothing |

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
