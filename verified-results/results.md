# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T07:51:10.070192+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49083371016
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ad68a772297962c570e7ede1d6dd48328d0de542 (atomic ledger/results publication)
**Ledger generation:** 3984 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.15 | 104.418 | 87.561 | +4.82% | +0.37% | 4.58x | 1.6 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.824 | 99.956 | 80.436 | +6.99% | +0.90% | 5.79x | 5.9 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 4.0091 | 87.242 | 81.877 | +5.88% | -0.44% | 1.75x | 5.0 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002489 | 82.971 | 71.333 | +5.73% | -0.64% | 2.48x | 8.0 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 5 | SOL/USD | 58.19 | 81.987 | 67.628 | +1.93% | +0.07% | 2.40x | 1.7 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02397 | 79.153 | 71.920 | +7.59% | +1.27% | 1.09x | 20.9 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5314 | 77.305 | 70.682 | +2.35% | +0.33% | 1.50x | 1.6 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 732.46 | 77.302 | 71.197 | +2.59% | +0.04% | 1.59x | 3.8 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1492.01 | 74.292 | 71.536 | +2.37% | +0.08% | 1.24x | 0.1 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 48593.2 | 66.675 | 69.555 | +2.08% | +0.18% | 0.62x | 0.0 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.125867 | 63.953 | 56.513 | +2.40% | +0.25% | 1.62x | 2.4 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79175 | 63.216 | 67.681 | +1.87% | +0.03% | 0.54x | 0.9 | 2026-12-13T07:51:03.745163+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 87.561 | 62.15 | +0.37% | 4.58x |
| 2 | UNI/USD | 81.877 | 4.0091 | -0.44% | 1.75x |
| 3 | VVV/USD | 80.436 | 23.824 | +0.90% | 5.79x |
| 4 | KAS/USD | 71.920 | 0.02397 | +1.27% | 1.09x |
| 5 | ETH/USD | 71.536 | 1492.01 | +0.08% | 1.24x |
| 6 | PUMP/USD | 71.333 | 0.002489 | -0.64% | 2.48x |
| 7 | ZEC/USD | 71.197 | 732.46 | +0.04% | 1.59x |
| 8 | NEAR/USD | 70.682 | 2.5314 | +0.33% | 1.50x |
| 9 | XBT/USD | 69.555 | 48593.2 | +0.18% | 0.62x |
| 10 | XRP/USD | 67.681 | 0.79175 | +0.03% | 0.54x |
| 11 | SOL/USD | 67.628 | 58.19 | +0.07% | 2.40x |
| 12 | XLM/USD | 56.513 | 0.125867 | +0.25% | 1.62x |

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

- Persisted scans: 3984; predictions: 38036; observations: 2410724.
- Matured sampled outcomes across 1/6/24/48h: 111271; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 917 (sampled only; not a success-rate estimate).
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

**Writer:** 49083371016 · **Generation:** 3984 · **Legacy run:** 49083371016
**Main quote time:** 2026-12-13T07:51:10.070192+00:00 · **Legacy report time:** 2026-12-13T07:52:03.186890+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.15 | 104.42 | +0.37% | 4.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.824 | 99.96 | +0.90% | 5.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD | 4.0091 | 87.24 | -0.44% | 1.75x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.002489 | 82.97 | -0.64% | 2.48x | STRONG 71/100 | HIGH 66/100 | Watch |
| 5 | SOL/USD | 58.19 | 81.99 | +0.07% | 2.40x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | KAS/USD ⭐ | 0.02397 | 79.15 | +1.27% | 1.09x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 7 | NEAR/USD ⭐ | 2.5314 | 77.31 | +0.33% | 1.50x | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD | 732.46 | 77.30 | +0.04% | 1.59x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD ⭐ | 1492.01 | 74.29 | +0.08% | 1.24x | STRONG 72/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 48593.2 | 66.68 | +0.18% | 0.62x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD ⭐ | 0.125867 | 63.95 | +0.25% | 1.62x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 12 | XRP/USD | 0.79175 | 63.22 | +0.03% | 0.54x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.06 | 100.00 | +0.37% | 4.58x | 7307 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.824 | 85.74 | +0.90% | 5.79x | 4803 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1491.82 | 81.29 | +0.08% | 1.24x | 27487 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | DOT/USD | 0.5572 | 79.09 | +0.36% | 1.21x | 7822 | STRONG 75/100 | HIGH 67/100 | Watch |
| 5 | KAS/USD ⭐ | 0.02397 | 78.58 | +1.27% | 1.09x | 3806 | STRONG 79/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.5297 | 76.07 | +0.33% | 1.50x | 9463 | STRONG 93/100 | HIGH 55/100 | Watch |
| 7 | XLM/USD ⭐ | 0.125867 | 75.44 | +0.25% | 1.62x | 5522 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, VVV/USD, KAS/USD, NEAR/USD, ETH/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
