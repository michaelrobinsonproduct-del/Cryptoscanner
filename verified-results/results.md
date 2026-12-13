# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T17:16:12.962780+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49138609015
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bb18a01f299d760f352b252d9e25489ebc90daaa (atomic ledger/results publication)
**Ledger generation:** 4025 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4951 | 73.015 | 58.995 | +0.89% | -0.20% | 3.12x | 4.4 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.11 | 67.353 | 75.670 | +3.07% | +0.18% | 0.08x | 1.6 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SOL/USD | 57.46 | 56.500 | 58.667 | +0.65% | +0.02% | 0.77x | 1.7 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 4 | UNI/USD | 3.9365 | 54.703 | 65.701 | +3.96% | -0.32% | 0.06x | 5.1 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 719.56 | 54.129 | 58.932 | +0.78% | -0.07% | 0.55x | 3.1 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1469.27 | 52.585 | 60.614 | +0.81% | +0.07% | 0.16x | 0.1 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.757 | 52.188 | 37.362 | +0.70% | -0.03% | 4.13x | 3.5 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | VVV/USD | 23.019 | 52.079 | 59.512 | +3.37% | +0.18% | 0.17x | 7.8 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78293 | 51.125 | 59.796 | +0.74% | +0.09% | 0.09x | 0.8 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.20648 | 42.622 | 43.001 | +1.12% | +0.09% | 0.92x | 4.2 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.275885 | 40.529 | 41.792 | +1.15% | +0.07% | 0.84x | 2.9 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 12 | FARTCOIN/USD | 0.05768 | 36.504 | 28.500 | +0.31% | +0.14% | 1.73x | 12.1 | 2026-12-13T17:16:04.637472+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 75.670 | 61.11 | +0.18% | 0.08x |
| 2 | UNI/USD | 65.701 | 3.9365 | -0.32% | 0.06x |
| 3 | ETH/USD | 60.614 | 1469.27 | +0.07% | 0.16x |
| 4 | XRP/USD | 59.796 | 0.78293 | +0.09% | 0.09x |
| 5 | VVV/USD | 59.512 | 23.019 | +0.18% | 0.17x |
| 6 | NEAR/USD | 58.995 | 2.4951 | -0.20% | 3.12x |
| 7 | ZEC/USD | 58.932 | 719.56 | -0.07% | 0.55x |
| 8 | SOL/USD | 58.667 | 57.46 | +0.02% | 0.77x |
| 9 | LINK/USD | 43.001 | 7.20648 | +0.09% | 0.92x |
| 10 | TRX/USD | 41.792 | 0.275885 | +0.07% | 0.84x |
| 11 | AVAX/USD | 37.362 | 5.757 | -0.03% | 4.13x |
| 12 | FARTCOIN/USD | 28.500 | 0.05768 | +0.14% | 1.73x |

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

- Persisted scans: 4025; predictions: 38528; observations: 2435406.
- Matured sampled outcomes across 1/6/24/48h: 113239; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 962 (sampled only; not a success-rate estimate).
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

**Writer:** 49138609015 · **Generation:** 4025 · **Legacy run:** 49138609015
**Main quote time:** 2026-12-13T17:16:12.962780+00:00 · **Legacy report time:** 2026-12-13T17:16:53.905948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.4951 | 73.01 | -0.20% | 3.12x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 61.11 | 67.35 | +0.18% | 0.08x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 3 | SOL/USD | 57.46 | 56.50 | +0.02% | 0.77x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 4 | UNI/USD | 3.9365 | 54.70 | -0.32% | 0.06x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ZEC/USD | 719.56 | 54.13 | -0.07% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ETH/USD | 1469.27 | 52.59 | +0.07% | 0.16x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | AVAX/USD | 5.757 | 52.19 | -0.03% | 4.13x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | VVV/USD | 23.019 | 52.08 | +0.18% | 0.17x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.78293 | 51.13 | +0.09% | 0.09x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.20648 | 42.62 | +0.09% | 0.92x | WEAK 41/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.275885 | 40.53 | +0.07% | 0.84x | WEAK 40/100 | HIGH 67/100 | Watch |
| 12 | FARTCOIN/USD | 0.05768 | 36.50 | +0.14% | 1.73x | MODERATE 48/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 4.832 | 76.10 | +0.60% | 24.05x | 2025 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
