# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T09:15:38.994917+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50017430287
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a7f2d646a8b78f699335d0c2621fa7d5742426f (atomic ledger/results publication)
**Ledger generation:** 4478 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.40028 | 113.267 | 98.190 | +6.39% | +0.02% | 14.30x | 3.1 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ADA/USD | 0.125424 | 86.697 | 80.624 | +4.13% | +0.24% | 1.49x | 6.5 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1402.69 | 84.526 | 77.391 | +3.23% | +0.02% | 1.70x | 0.4 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 56.26 | 84.306 | 81.387 | +3.90% | +0.11% | 1.24x | 1.8 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5494 | 82.799 | 83.056 | +4.27% | +0.11% | 0.92x | 3.6 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7544 | 82.638 | 75.636 | +2.96% | -0.02% | 1.71x | 0.1 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AAVE/USD | 91.69 | 81.707 | 87.931 | +6.25% | -0.12% | 0.44x | 7.6 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TAO/USD | 157.7533 | 79.304 | 82.417 | +4.32% | +0.08% | 0.65x | 4.9 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 64.78 | 77.397 | 67.889 | +1.95% | -0.31% | 2.10x | 1.5 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 10 | FARTCOIN/USD | 0.06804 | 76.975 | 79.034 | +8.26% | +0.62% | 0.48x | 14.7 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 44837.2 | 75.467 | 68.618 | +1.95% | -0.12% | 1.74x | 0.0 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5571 | 73.980 | 71.291 | +4.38% | -0.09% | 1.31x | 1.8 | 2026-12-17T09:15:30.672325+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 98.190 | 7.40028 | +0.02% | 14.30x |
| 2 | AAVE/USD | 87.931 | 91.69 | -0.12% | 0.44x |
| 3 | SUI/USD | 83.056 | 0.5494 | +0.11% | 0.92x |
| 4 | TAO/USD | 82.417 | 157.7533 | +0.08% | 0.65x |
| 5 | SOL/USD | 81.387 | 56.26 | +0.11% | 1.24x |
| 6 | ADA/USD | 80.624 | 0.125424 | +0.24% | 1.49x |
| 7 | FARTCOIN/USD | 79.034 | 0.06804 | +0.62% | 0.48x |
| 8 | ETH/USD | 77.391 | 1402.69 | +0.02% | 1.70x |
| 9 | XRP/USD | 75.636 | 0.7544 | -0.02% | 1.71x |
| 10 | DOT/USD | 71.291 | 0.5571 | -0.09% | 1.31x |
| 11 | XBT/USD | 68.618 | 44837.2 | -0.12% | 1.74x |
| 12 | HYPE/USD | 67.889 | 64.78 | -0.31% | 2.10x |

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

- Persisted scans: 4478; predictions: 43608; observations: 2706934.
- Matured sampled outcomes across 1/6/24/48h: 128583; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50017430287 · **Generation:** 4478 · **Legacy run:** 50017430287
**Main quote time:** 2026-12-17T09:15:38.994917+00:00 · **Legacy report time:** 2026-12-17T09:16:05.366141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.40028 | 113.27 | +0.02% | 14.30x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ADA/USD ⭐ | 0.125424 | 86.70 | +0.24% | 1.49x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1402.69 | 84.53 | +0.02% | 1.70x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 56.26 | 84.31 | +0.11% | 1.24x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | SUI/USD | 0.5494 | 82.80 | +0.11% | 0.92x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.7544 | 82.64 | -0.02% | 1.71x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | AAVE/USD | 91.69 | 81.71 | -0.12% | 0.44x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | TAO/USD | 157.7533 | 79.30 | +0.08% | 0.65x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 64.78 | 77.40 | -0.31% | 2.10x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 10 | FARTCOIN/USD | 0.06804 | 76.97 | +0.62% | 0.48x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 44837.2 | 75.47 | -0.12% | 1.74x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | DOT/USD | 0.5571 | 73.98 | -0.09% | 1.31x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 56.31 | 97.59 | +0.11% | 1.24x | 30558 | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | ADA/USD ⭐ | 0.125474 | 95.97 | +0.24% | 1.49x | 8855 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
