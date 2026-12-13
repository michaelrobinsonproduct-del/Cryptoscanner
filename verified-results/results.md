# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T01:05:29.987720+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49048627184
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 35f5db861b45eee2e679359616769922b3b0b7f5 (atomic ledger/results publication)
**Ledger generation:** 3954 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1463.5 | 72.938 | 57.843 | +0.41% | +0.02% | 3.57x | 0.1 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5079 | 62.632 | 57.900 | +1.40% | +0.22% | 1.37x | 3.6 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78135 | 61.900 | 58.308 | +0.54% | +0.06% | 1.33x | 0.9 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 723.2 | 58.818 | 62.231 | +1.29% | +0.34% | 0.49x | 3.6 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 47734.6 | 56.994 | 56.929 | +0.28% | -0.01% | 1.01x | 0.0 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 57.32 | 56.191 | 56.948 | +0.40% | -0.12% | 0.99x | 1.7 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 59.6 | 55.272 | 57.821 | +0.52% | -0.15% | 0.82x | 1.7 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | LTC/USD | 40.13 | 55.246 | 57.601 | +0.73% | -0.20% | 0.86x | 5.0 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0478284 | 51.575 | 41.244 | +0.57% | +0.15% | 1.96x | 0.4 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XMR/USD | 348.09 | 50.138 | 60.386 | +1.04% | -0.26% | 0.10x | 3.7 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TAO/USD | 148.7518 | 43.038 | 46.369 | +0.66% | -0.01% | 0.67x | 4.9 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.123477 | 42.882 | 42.227 | +0.46% | +0.16% | 0.98x | 0.6 | 2026-12-13T01:05:22.083912+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 62.231 | 723.2 | +0.34% | 0.49x |
| 2 | XMR/USD | 60.386 | 348.09 | -0.26% | 0.10x |
| 3 | XRP/USD | 58.308 | 0.78135 | +0.06% | 1.33x |
| 4 | NEAR/USD | 57.900 | 2.5079 | +0.22% | 1.37x |
| 5 | ETH/USD | 57.843 | 1463.5 | +0.02% | 3.57x |
| 6 | HYPE/USD | 57.821 | 59.6 | -0.15% | 0.82x |
| 7 | LTC/USD | 57.601 | 40.13 | -0.20% | 0.86x |
| 8 | SOL/USD | 56.948 | 57.32 | -0.12% | 0.99x |
| 9 | XBT/USD | 56.929 | 47734.6 | -0.01% | 1.01x |
| 10 | TAO/USD | 46.369 | 148.7518 | -0.01% | 0.67x |
| 11 | XLM/USD | 42.227 | 0.123477 | +0.16% | 0.98x |
| 12 | XDG/USD | 41.244 | 0.0478284 | +0.15% | 1.96x |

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

- Persisted scans: 3954; predictions: 37676; observations: 2392664.
- Matured sampled outcomes across 1/6/24/48h: 109877; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 885 (sampled only; not a success-rate estimate).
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

**Writer:** 49048627184 · **Generation:** 3954 · **Legacy run:** 49048627184
**Main quote time:** 2026-12-13T01:05:29.987720+00:00 · **Legacy report time:** 2026-12-13T01:06:10.392996+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1463.5 | 72.94 | +0.02% | 3.57x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5079 | 62.63 | +0.22% | 1.37x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.78135 | 61.90 | +0.06% | 1.33x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 723.2 | 58.82 | +0.34% | 0.49x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 47734.6 | 56.99 | -0.01% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 57.32 | 56.19 | -0.12% | 0.99x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | HYPE/USD | 59.6 | 55.27 | -0.15% | 0.82x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | LTC/USD | 40.13 | 55.25 | -0.20% | 0.86x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | XDG/USD ⭐ | 0.0478284 | 51.57 | +0.15% | 1.96x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | XMR/USD | 348.09 | 50.14 | -0.26% | 0.10x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TAO/USD | 148.7518 | 43.04 | -0.01% | 0.67x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.123477 | 42.88 | +0.16% | 0.98x | WEAK 41/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5116 | 61.73 | +0.22% | 1.37x | 7546 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78156 | 58.72 | +0.06% | 1.33x | 15069 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD | 3.584e-06 | 55.97 | +0.39% | 2.05x | 2561 | STRONG 83/100 | HIGH 60/100 | Watch |
| 4 | UNI/USD | 3.8398 | 55.63 | +0.35% | 2.68x | 5609 | STRONG 83/100 | HIGH 60/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0478284 | 51.61 | +0.15% | 1.96x | 3240 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, XRP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
