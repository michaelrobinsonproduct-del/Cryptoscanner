# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T08:03:15.736226+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49493006285
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 251cfa337a6e7ffb9a1a1204f9a07f6a13c1f2e3 (atomic ledger/results publication)
**Ledger generation:** 4225 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.04106 | 64.791 | 70.774 | +6.87% | -2.23% | 1.52x | 12.2 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | XAUT/USD | 3690.4 | 56.550 | 41.238 | +1.19% | +0.06% | 6.00x | 0.3 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 3 | SYN/USD | 0.0748 | 54.242 | 41.801 | +4.32% | -0.14% | 2.31x | 40.2 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | WEAK 42/100 | EXTREME 95/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00764 | 53.032 | 63.307 | +5.09% | -1.16% | 0.55x | 26.2 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | QNT/USD | 112.68 | 52.969 | 49.478 | +1.34% | -0.73% | 1.71x | 6.2 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CAP/USD | 0.128971 | 52.115 | 37.714 | +0.42% | +0.31% | 2.29x | 6.2 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | STRK/USD | 0.0427 | 51.339 | 41.687 | +0.87% | +1.73% | 1.10x | 14.0 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09287 | 49.347 | 57.761 | +2.05% | +0.12% | 0.10x | 5.4 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | INJ/USD | 4.697 | 43.911 | 48.981 | +1.60% | -0.55% | 0.77x | 6.4 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07103 | 41.825 | 45.837 | +1.54% | +0.27% | 0.46x | 4.2 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PAXG/USD | 3688.88 | 36.517 | 45.716 | +1.27% | +0.00% | 0.08x | 0.1 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.08203 | 30.332 | 37.444 | +0.87% | -0.24% | 0.41x | 2.4 | 2026-12-15T08:03:11.217262+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SAPIEN/USD | 70.774 | 0.04106 | -2.23% | 1.52x |
| 2 | MON/USD | 63.307 | 0.00764 | -1.16% | 0.55x |
| 3 | ALGO/USD | 57.761 | 0.09287 | +0.12% | 0.10x |
| 4 | QNT/USD | 49.478 | 112.68 | -0.73% | 1.71x |
| 5 | INJ/USD | 48.981 | 4.697 | -0.55% | 0.77x |
| 6 | CC/USD | 45.837 | 0.07103 | +0.27% | 0.46x |
| 7 | PAXG/USD | 45.716 | 3688.88 | +0.00% | 0.08x |
| 8 | SYN/USD | 41.801 | 0.0748 | -0.14% | 2.31x |
| 9 | STRK/USD | 41.687 | 0.0427 | +1.73% | 1.10x |
| 10 | XAUT/USD | 41.238 | 3690.4 | +0.06% | 6.00x |
| 11 | CAP/USD | 37.714 | 0.128971 | +0.31% | 2.29x |
| 12 | TRUST/USD | 37.444 | 0.08203 | -0.24% | 0.41x |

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

- Persisted scans: 4225; predictions: 40616; observations: 2555796.
- Matured sampled outcomes across 1/6/24/48h: 121311; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 980 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49493006285 · **Generation:** 4225 · **Legacy run:** 49493006285
**Main quote time:** 2026-12-15T08:03:15.736226+00:00 · **Legacy report time:** 2026-12-15T08:03:46.796713+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.04106 | 64.79 | -2.23% | 1.52x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | XAUT/USD ⭐ | 3690.4 | 56.55 | +0.06% | 6.00x | STRONG 83/100 | HIGH 60/100 | Watch |
| 3 | SYN/USD | 0.0748 | 54.24 | -0.14% | 2.31x | WEAK 42/100 | EXTREME 95/100 | Do nothing |
| 4 | MON/USD | 0.00764 | 53.03 | -1.16% | 0.55x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 5 | QNT/USD | 112.68 | 52.97 | -0.73% | 1.71x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 6 | CAP/USD ⭐ | 0.128971 | 52.11 | +0.31% | 2.29x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | STRK/USD ⭐ | 0.0427 | 51.34 | +1.73% | 1.10x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.09287 | 49.35 | +0.12% | 0.10x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | INJ/USD | 4.697 | 43.91 | -0.55% | 0.77x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 10 | CC/USD | 0.07103 | 41.83 | +0.27% | 0.46x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | PAXG/USD | 3688.88 | 36.52 | +0.00% | 0.08x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRUST/USD | 0.08203 | 30.33 | -0.24% | 0.41x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD | 0.4496 | 73.17 | +0.67% | 4.72x | 6846 | STRONG 77/100 | VERY_HIGH 77/100 | Watch |
| 2 | XAUT/USD ⭐ | 3690.4 | 51.12 | +0.06% | 6.00x | 1484 | STRONG 81/100 | HIGH 60/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04284 | 49.61 | +1.73% | 1.10x | 7002 | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 4 | CAP/USD ⭐ | 0.128973 | 37.85 | +0.31% | 2.29x | 9831 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XAUT/USD, CAP/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
