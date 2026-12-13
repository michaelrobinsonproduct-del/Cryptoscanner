# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T23:41:19.456860+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49179544168
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ec3adad43cbd21197cd46226d3668cf16cfc9a81 (atomic ledger/results publication)
**Ledger generation:** 4051 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.5 | 78.966 | 79.466 | +3.73% | +0.02% | 0.94x | 3.3 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 23.445 | 75.728 | 73.524 | +5.29% | -0.20% | 1.32x | 6.8 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9746 | 71.330 | 76.685 | +4.97% | -0.13% | 0.53x | 4.3 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02411 | 69.792 | 71.461 | +8.21% | +0.04% | 0.81x | 16.6 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | DOT/USD | 0.558 | 66.047 | 56.872 | +3.70% | +0.09% | 1.87x | 1.8 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 6 | LINK/USD | 7.21176 | 57.491 | 43.356 | +1.19% | -0.17% | 7.63x | 2.8 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ETH/USD | 1471.84 | 56.974 | 61.848 | +0.98% | -0.09% | 0.56x | 0.1 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.78629 | 55.789 | 62.951 | +1.17% | +0.06% | 0.25x | 0.5 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 57.42 | 53.041 | 58.175 | +0.58% | -0.19% | 0.58x | 1.7 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.5071 | 52.860 | 62.200 | +1.37% | +0.02% | 0.06x | 4.8 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZEC/USD | 721.54 | 50.532 | 60.462 | +1.06% | -0.17% | 0.09x | 3.9 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.1233 | 50.187 | 43.385 | +0.31% | +0.01% | 1.67x | 2.2 | 2026-12-13T23:41:13.304632+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 79.466 | 61.5 | +0.02% | 0.94x |
| 2 | UNI/USD | 76.685 | 3.9746 | -0.13% | 0.53x |
| 3 | VVV/USD | 73.524 | 23.445 | -0.20% | 1.32x |
| 4 | KAS/USD | 71.461 | 0.02411 | +0.04% | 0.81x |
| 5 | XRP/USD | 62.951 | 0.78629 | +0.06% | 0.25x |
| 6 | NEAR/USD | 62.200 | 2.5071 | +0.02% | 0.06x |
| 7 | ETH/USD | 61.848 | 1471.84 | -0.09% | 0.56x |
| 8 | ZEC/USD | 60.462 | 721.54 | -0.17% | 0.09x |
| 9 | SOL/USD | 58.175 | 57.42 | -0.19% | 0.58x |
| 10 | DOT/USD | 56.872 | 0.558 | +0.09% | 1.87x |
| 11 | XLM/USD | 43.385 | 0.1233 | +0.01% | 1.67x |
| 12 | LINK/USD | 43.356 | 7.21176 | -0.17% | 7.63x |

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

- Persisted scans: 4051; predictions: 38840; observations: 2451058.
- Matured sampled outcomes across 1/6/24/48h: 114595; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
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

**Writer:** 49179544168 · **Generation:** 4051 · **Legacy run:** 49179544168
**Main quote time:** 2026-12-13T23:41:19.456860+00:00 · **Legacy report time:** 2026-12-13T23:42:12.049013+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.5 | 78.97 | +0.02% | 0.94x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD | 23.445 | 75.73 | -0.20% | 1.32x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD | 3.9746 | 71.33 | -0.13% | 0.53x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 4 | KAS/USD | 0.02411 | 69.79 | +0.04% | 0.81x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 5 | DOT/USD ⭐ | 0.558 | 66.05 | +0.09% | 1.87x | STRONG 78/100 | HIGH 60/100 | Watch |
| 6 | LINK/USD | 7.21176 | 57.49 | -0.17% | 7.63x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 7 | ETH/USD | 1471.84 | 56.97 | -0.09% | 0.56x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XRP/USD | 0.78629 | 55.79 | +0.06% | 0.25x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 57.42 | 53.04 | -0.19% | 0.58x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NEAR/USD | 2.5071 | 52.86 | +0.02% | 0.06x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZEC/USD | 721.54 | 50.53 | -0.17% | 0.09x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.1233 | 50.19 | +0.01% | 1.67x | MODERATE 60/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 375.35 | 98.18 | +1.40% | 1.64x | 9446 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5572 | 80.89 | +0.09% | 1.87x | 8913 | STRONG 85/100 | HIGH 60/100 | Watch |
| 3 | PEPE/USD | 3.626e-06 | 72.86 | +0.17% | 3.74x | 2435 | STRONG 81/100 | HIGH 60/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
