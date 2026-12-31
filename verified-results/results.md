# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T22:41:38.400332+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53049273672
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1405567930235c81dd566cc4b5fa68a4ad8df38d (atomic ledger/results publication)
**Ledger generation:** 6093 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10395 | 105.256 | 99.519 | +6.80% | +1.37% | 0.89x | 1.0 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003713 | 89.066 | 93.482 | +6.63% | -0.16% | 0.64x | 8.1 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 70.66 | 88.553 | 99.292 | +6.79% | -0.40% | 0.12x | 1.4 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZEC/USD | 1024.39 | 81.739 | 87.088 | +5.24% | -0.84% | 0.89x | 9.2 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07729 | 81.319 | 83.063 | +5.03% | -0.04% | 0.84x | 14.3 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.03842 | 73.023 | 76.078 | +6.22% | +0.50% | 0.45x | 5.2 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | ETH/USD | 1605.03 | 65.809 | 59.565 | +0.66% | -0.13% | 1.69x | 0.1 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.73955 | 56.958 | 62.833 | +3.19% | -0.70% | 0.76x | 8.5 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | PAXG/USD | 3554.96 | 51.975 | 49.900 | +1.37% | +0.01% | 1.20x | 1.6 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ACU/USD | 0.1095 | 47.021 | 57.751 | +4.19% | -0.73% | 0.29x | 9.1 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | XMR/USD | 398.07 | 44.085 | 48.579 | +0.40% | +0.38% | 0.36x | 5.0 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003569 | 42.541 | 37.800 | +0.48% | +0.11% | 1.42x | 5.6 | 2026-12-31T22:41:32.450731+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.519 | 0.10395 | +1.37% | 0.89x |
| 2 | HYPE/USD | 99.292 | 70.66 | -0.40% | 0.12x |
| 3 | PUMP/USD | 93.482 | 0.003713 | -0.16% | 0.64x |
| 4 | ZEC/USD | 87.088 | 1024.39 | -0.84% | 0.89x |
| 5 | STRK/USD | 83.063 | 0.07729 | -0.04% | 0.84x |
| 6 | ZAMA/USD | 76.078 | 0.03842 | +0.50% | 0.45x |
| 7 | DGAI/USD | 62.833 | 0.73955 | -0.70% | 0.76x |
| 8 | ETH/USD | 59.565 | 1605.03 | -0.13% | 1.69x |
| 9 | ACU/USD | 57.751 | 0.1095 | -0.73% | 0.29x |
| 10 | PAXG/USD | 49.900 | 3554.96 | +0.01% | 1.20x |
| 11 | XMR/USD | 48.579 | 398.07 | +0.38% | 0.36x |
| 12 | PENGU/USD | 37.800 | 0.003569 | +0.11% | 1.42x |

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

- Persisted scans: 6093; predictions: 59081; observations: 3679811.
- Matured sampled outcomes across 1/6/24/48h: 182589; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1330 (sampled only; not a success-rate estimate).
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

**Writer:** 53049273672 · **Generation:** 6093 · **Legacy run:** 53049273672
**Main quote time:** 2026-12-31T22:41:38.400332+00:00 · **Legacy report time:** 2026-12-31T22:42:28.373430+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10395 | 105.26 | +1.37% | 0.89x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD | 0.003713 | 89.07 | -0.16% | 0.64x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD | 70.66 | 88.55 | -0.40% | 0.12x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZEC/USD | 1024.39 | 81.74 | -0.84% | 0.89x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | STRK/USD | 0.07729 | 81.32 | -0.04% | 0.84x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 6 | ZAMA/USD | 0.03842 | 73.02 | +0.50% | 0.45x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 7 | ETH/USD | 1605.03 | 65.81 | -0.13% | 1.69x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.73955 | 56.96 | -0.70% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | PAXG/USD | 3554.96 | 51.97 | +0.01% | 1.20x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 10 | ACU/USD | 0.1095 | 47.02 | -0.73% | 0.29x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | XMR/USD | 398.07 | 44.08 | +0.38% | 0.36x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | PENGU/USD | 0.003569 | 42.54 | +0.11% | 1.42x | MODERATE 56/100 | HIGH 55/100 | Watch |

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
