# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T22:00:26.311111+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49168989861
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 621b5442bb4807b14e995f3474d36e89379ee818 (atomic ledger/results publication)
**Ledger generation:** 4044 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.61 | 95.443 | 80.767 | +3.91% | -0.06% | 3.60x | 3.2 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78873 | 70.925 | 64.325 | +1.49% | -0.16% | 1.74x | 2.2 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5112 | 61.241 | 62.966 | +1.54% | -0.01% | 0.83x | 5.6 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SOL/USD | 57.72 | 58.192 | 60.992 | +1.10% | -0.17% | 0.81x | 3.5 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | XLM/USD | 0.123287 | 56.099 | 41.937 | +0.30% | -0.17% | 4.62x | 7.1 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47878.9 | 55.239 | 59.051 | +0.58% | -0.07% | 0.65x | 0.0 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1476.12 | 54.983 | 63.904 | +1.28% | -0.12% | 0.17x | 0.1 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ZEC/USD | 725.33 | 53.765 | 60.599 | +1.59% | -0.36% | 0.50x | 11.0 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.09403 | 48.081 | 50.401 | +1.60% | +0.00% | 0.77x | 6.4 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5572 | 47.719 | 53.140 | +3.55% | -0.04% | 0.48x | 7.2 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5809 | 33.212 | 37.608 | +0.43% | -0.14% | 0.63x | 3.4 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.766 | 31.546 | 38.082 | +0.86% | -0.17% | 0.43x | 3.5 | 2026-12-13T22:00:18.504600+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 80.767 | 61.61 | -0.06% | 3.60x |
| 2 | XRP/USD | 64.325 | 0.78873 | -0.16% | 1.74x |
| 3 | ETH/USD | 63.904 | 1476.12 | -0.12% | 0.17x |
| 4 | NEAR/USD | 62.966 | 2.5112 | -0.01% | 0.83x |
| 5 | SOL/USD | 60.992 | 57.72 | -0.17% | 0.81x |
| 6 | ZEC/USD | 60.599 | 725.33 | -0.36% | 0.50x |
| 7 | XBT/USD | 59.051 | 47878.9 | -0.07% | 0.65x |
| 8 | DOT/USD | 53.140 | 0.5572 | -0.04% | 0.48x |
| 9 | ALGO/USD | 50.401 | 0.09403 | +0.00% | 0.77x |
| 10 | XLM/USD | 41.937 | 0.123287 | -0.17% | 4.62x |
| 11 | AVAX/USD | 38.082 | 5.766 | -0.17% | 0.43x |
| 12 | SUI/USD | 37.608 | 0.5809 | -0.14% | 0.63x |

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

- Persisted scans: 4044; predictions: 38756; observations: 2446844.
- Matured sampled outcomes across 1/6/24/48h: 114235; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 973 (sampled only; not a success-rate estimate).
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

**Writer:** 49168989861 · **Generation:** 4044 · **Legacy run:** 49168989861
**Main quote time:** 2026-12-13T22:00:26.311111+00:00 · **Legacy report time:** 2026-12-13T22:01:06.560928+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.61 | 95.44 | -0.06% | 3.60x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.78873 | 70.93 | -0.16% | 1.74x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.5112 | 61.24 | -0.01% | 0.83x | WEAK 36/100 | HIGH 68/100 | Watch |
| 4 | SOL/USD | 57.72 | 58.19 | -0.17% | 0.81x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | XLM/USD | 0.123287 | 56.10 | -0.17% | 4.62x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47878.9 | 55.24 | -0.07% | 0.65x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ETH/USD | 1476.12 | 54.98 | -0.12% | 0.17x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ZEC/USD | 725.33 | 53.76 | -0.36% | 0.50x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | ALGO/USD | 0.09403 | 48.08 | +0.00% | 0.77x | WEAK 44/100 | HIGH 62/100 | Watch |
| 10 | DOT/USD | 0.5572 | 47.72 | -0.04% | 0.48x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | SUI/USD | 0.5809 | 33.21 | -0.14% | 0.63x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | AVAX/USD | 5.766 | 31.55 | -0.17% | 0.43x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 356 | 83.10 | +0.70% | 1.10x | 9257 | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD | 0.03869 | 72.42 | +0.60% | 1.96x | 2893 | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
