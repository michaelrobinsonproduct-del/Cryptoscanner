# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T03:57:31.822759+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49458759157
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e6320f1b1277998bb5f66b2b0e40eb71a8aa236 (atomic ledger/results publication)
**Ledger generation:** 4201 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 112.79 | 67.273 | 50.358 | +1.44% | +0.38% | 2.65x | 5.3 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 356.83 | 57.367 | 55.842 | +1.02% | -0.19% | 1.25x | 12.6 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09248 | 54.992 | 50.748 | +1.63% | +0.23% | 1.31x | 8.7 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TIA/USD | 0.2283 | 54.545 | 38.448 | +1.20% | +0.22% | 3.61x | 4.4 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03485 | 48.703 | 54.857 | +1.28% | +0.40% | 0.18x | 2.9 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MON/USD | 0.00755 | 47.662 | 55.827 | +3.85% | -0.13% | 0.25x | 26.6 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3674.4 | 41.029 | 38.110 | +0.75% | -0.08% | 1.33x | 0.3 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ICNT/USD | 0.4489 | 40.034 | 48.455 | +2.91% | -0.22% | 0.27x | 17.8 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.002991 | 36.827 | 29.371 | +0.27% | -0.30% | 1.90x | 10.0 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.1003 | 30.860 | 38.623 | +0.80% | +0.30% | 0.07x | 20.0 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | CC/USD | 0.07023 | 30.170 | 37.722 | +0.40% | -0.20% | 0.34x | 2.8 | 2026-12-15T03:57:24.984822+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 55.842 | 356.83 | -0.19% | 1.25x |
| 2 | MON/USD | 55.827 | 0.00755 | -0.13% | 0.25x |
| 3 | NIGHT/USD | 54.857 | 0.03485 | +0.40% | 0.18x |
| 4 | ALGO/USD | 50.748 | 0.09248 | +0.23% | 1.31x |
| 5 | QNT/USD | 50.358 | 112.79 | +0.38% | 2.65x |
| 6 | ICNT/USD | 48.455 | 0.4489 | -0.22% | 0.27x |
| 7 | ENA/USD | 38.623 | 0.1003 | +0.30% | 0.07x |
| 8 | TIA/USD | 38.448 | 0.2283 | +0.22% | 3.61x |
| 9 | XAUT/USD | 38.110 | 3674.4 | -0.08% | 1.33x |
| 10 | CC/USD | 37.722 | 0.07023 | -0.20% | 0.34x |
| 11 | PENGU/USD | 29.371 | 0.002991 | -0.30% | 1.90x |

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

- Persisted scans: 4201; predictions: 40354; observations: 2541348.
- Matured sampled outcomes across 1/6/24/48h: 120472; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 978 (sampled only; not a success-rate estimate).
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

**Writer:** 49458759157 · **Generation:** 4201 · **Legacy run:** 49458759157
**Main quote time:** 2026-12-15T03:57:31.822759+00:00 · **Legacy report time:** 2026-12-15T03:57:56.594527+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 112.79 | 67.27 | +0.38% | 2.65x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 356.83 | 57.37 | -0.19% | 1.25x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 3 | ALGO/USD ⭐ | 0.09248 | 54.99 | +0.23% | 1.31x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | TIA/USD ⭐ | 0.2283 | 54.55 | +0.22% | 3.61x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 5 | NIGHT/USD | 0.03485 | 48.70 | +0.40% | 0.18x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | MON/USD | 0.00755 | 47.66 | -0.13% | 0.25x | WEAK 19/100 | EXTREME 88/100 | Do nothing |
| 7 | XAUT/USD | 3674.4 | 41.03 | -0.08% | 1.33x | WEAK 41/100 | HIGH 66/100 | Watch |
| 8 | ICNT/USD | 0.4489 | 40.03 | -0.22% | 0.27x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | PENGU/USD | 0.002991 | 36.83 | -0.30% | 1.90x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | ENA/USD | 0.1003 | 30.86 | +0.30% | 0.07x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | CC/USD | 0.07023 | 30.17 | -0.20% | 0.34x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 112.79 | 64.44 | +0.38% | 2.65x | 5703 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09258 | 52.99 | +0.23% | 1.31x | 6703 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2283 | 49.63 | +0.22% | 3.61x | 2282 | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 4 | ADA/USD | 0.117964 | 42.30 | +0.05% | 1.42x | 6424 | MODERATE 56/100 | HIGH 55/100 | Watch |

**Same-run overlap:** QNT/USD, ALGO/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
