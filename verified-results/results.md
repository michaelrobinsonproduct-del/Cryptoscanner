# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T04:32:18.311687+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50972441606
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 224fb4e3b2cc6101f66a23cc4653931988a97272 (atomic ledger/results publication)
**Ledger generation:** 4970 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.1539 | 86.921 | 79.604 | +4.21% | +0.29% | 1.59x | 9.8 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | GEN/USD | 0.03354 | 83.070 | 58.979 | +9.68% | +1.82% | 2.81x | 44.7 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ETH/USD | 1498.22 | 73.163 | 60.832 | +0.84% | -0.53% | 2.64x | 0.1 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.7562 | 65.220 | 56.990 | +0.34% | -0.19% | 1.92x | 0.8 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 45696.3 | 61.085 | 65.855 | +1.55% | -0.38% | 0.71x | 0.0 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LTC/USD | 41.85 | 49.786 | 54.434 | +0.46% | -0.14% | 0.61x | 2.4 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.112289 | 49.681 | 53.406 | +0.80% | -0.21% | 0.73x | 1.5 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0480341 | 46.473 | 45.572 | +0.71% | -0.03% | 1.10x | 0.1 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 611.57 | 43.762 | 54.981 | +0.38% | -1.21% | 0.49x | 5.4 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.938e-06 | 33.459 | 38.042 | +0.66% | -0.13% | 0.61x | 5.1 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | STRK/USD | 0.04883 | 22.178 | 28.121 | +0.29% | -0.49% | 0.65x | 22.5 | 2026-12-22T04:32:11.444808+00:00 | Not calibrated | WEAK 6/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 79.604 | 0.1539 | +0.29% | 1.59x |
| 2 | XBT/USD | 65.855 | 45696.3 | -0.38% | 0.71x |
| 3 | ETH/USD | 60.832 | 1498.22 | -0.53% | 2.64x |
| 4 | GEN/USD | 58.979 | 0.03354 | +1.82% | 2.81x |
| 5 | XRP/USD | 56.990 | 0.7562 | -0.19% | 1.92x |
| 6 | ZEC/USD | 54.981 | 611.57 | -1.21% | 0.49x |
| 7 | LTC/USD | 54.434 | 41.85 | -0.14% | 0.61x |
| 8 | XLM/USD | 53.406 | 0.112289 | -0.21% | 0.73x |
| 9 | XDG/USD | 45.572 | 0.0480341 | -0.03% | 1.10x |
| 10 | PEPE/USD | 38.042 | 3.938e-06 | -0.13% | 0.61x |
| 11 | STRK/USD | 28.121 | 0.04883 | -0.49% | 0.65x |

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

- Persisted scans: 4970; predictions: 48354; observations: 3002996.
- Matured sampled outcomes across 1/6/24/48h: 141957; gap abstentions: 48609. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50972441606 · **Generation:** 4970 · **Legacy run:** 50972441606
**Main quote time:** 2026-12-22T04:32:18.311687+00:00 · **Legacy report time:** 2026-12-22T04:32:52.310957+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1539 | 86.92 | +0.29% | 1.59x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | GEN/USD ⭐ | 0.03354 | 83.07 | +1.82% | 2.81x | STRONG 92/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD | 1498.22 | 73.16 | -0.53% | 2.64x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.7562 | 65.22 | -0.19% | 1.92x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 45696.3 | 61.08 | -0.38% | 0.71x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | LTC/USD | 41.85 | 49.79 | -0.14% | 0.61x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XLM/USD | 0.112289 | 49.68 | -0.21% | 0.73x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.0480341 | 46.47 | -0.03% | 1.10x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | ZEC/USD | 611.57 | 43.76 | -1.21% | 0.49x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | PEPE/USD | 3.938e-06 | 33.46 | -0.13% | 0.61x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | STRK/USD | 0.04883 | 22.18 | -0.49% | 0.65x | WEAK 6/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1539 | 88.21 | +0.29% | 1.59x | 27647 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 2 | GEN/USD ⭐ | 0.03354 | 86.47 | +1.82% | 2.81x | 7690 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ONDO/USD, GEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
