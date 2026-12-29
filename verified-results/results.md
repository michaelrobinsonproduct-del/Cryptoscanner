# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T13:43:08.202952+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52532709662
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98fe9f83188c08f44edde98e20ffdc8a8d54013d (atomic ledger/results publication)
**Ledger generation:** 5809 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09412 | 83.820 | 89.959 | +6.35% | -0.31% | 0.54x | 1.1 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05696 | 83.201 | 59.728 | +4.51% | +1.69% | 3.72x | 22.9 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 38.424 | 73.925 | 83.790 | +4.65% | -0.65% | 0.34x | 7.5 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ANTS/USD | 0.4781 | 62.156 | 64.720 | +5.40% | -0.33% | 0.91x | 8.4 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2358 | 60.834 | 61.931 | +1.34% | -0.40% | 1.09x | 4.9 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 819.64 | 56.353 | 55.893 | +0.32% | -0.35% | 1.22x | 2.7 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003309 | 47.560 | 53.890 | +4.35% | -0.36% | 0.55x | 24.2 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 19/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.28598 | 44.816 | 40.825 | +0.59% | +0.03% | 1.38x | 1.9 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10829 | 44.333 | 51.329 | +1.58% | +0.04% | 0.28x | 9.2 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.02935 | 35.027 | 39.408 | +1.42% | -0.24% | 0.68x | 3.4 | 2026-12-29T13:43:01.638969+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.959 | 0.09412 | -0.31% | 0.54x |
| 2 | VVV/USD | 83.790 | 38.424 | -0.65% | 0.34x |
| 3 | ANTS/USD | 64.720 | 0.4781 | -0.33% | 0.91x |
| 4 | NEAR/USD | 61.931 | 2.2358 | -0.40% | 1.09x |
| 5 | STRK/USD | 59.728 | 0.05696 | +1.69% | 3.72x |
| 6 | ZEC/USD | 55.893 | 819.64 | -0.35% | 1.22x |
| 7 | PENGU/USD | 53.890 | 0.003309 | -0.36% | 0.55x |
| 8 | ALGO/USD | 51.329 | 0.10829 | +0.04% | 0.28x |
| 9 | TRX/USD | 40.825 | 0.28598 | +0.03% | 1.38x |
| 10 | ZAMA/USD | 39.408 | 0.02935 | -0.24% | 0.68x |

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

- Persisted scans: 5809; predictions: 55787; observations: 3508062.
- Matured sampled outcomes across 1/6/24/48h: 169801; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52532709662 · **Generation:** 5809 · **Legacy run:** 52532709662
**Main quote time:** 2026-12-29T13:43:08.202952+00:00 · **Legacy report time:** 2026-12-29T13:43:43.370772+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09412 | 83.82 | -0.31% | 0.54x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05696 | 83.20 | +1.69% | 3.72x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 3 | VVV/USD | 38.424 | 73.92 | -0.65% | 0.34x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | ANTS/USD | 0.4781 | 62.16 | -0.33% | 0.91x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 5 | NEAR/USD | 2.2358 | 60.83 | -0.40% | 1.09x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 819.64 | 56.35 | -0.35% | 1.22x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | PENGU/USD | 0.003309 | 47.56 | -0.36% | 0.55x | WEAK 19/100 | EXTREME 93/100 | Do nothing |
| 8 | TRX/USD | 0.28598 | 44.82 | +0.03% | 1.38x | MODERATE 57/100 | HIGH 55/100 | Watch |
| 9 | ALGO/USD | 0.10829 | 44.33 | +0.04% | 0.28x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZAMA/USD | 0.02935 | 35.03 | -0.24% | 0.68x | WEAK 23/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.104005 | 89.40 | +5.23% | 34.90x | 6900 | STRONG 85/100 | VERY_HIGH 82/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05675 | 88.78 | +1.69% | 3.72x | 6962 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
