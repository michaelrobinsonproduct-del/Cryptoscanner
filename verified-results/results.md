# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T17:48:45.111031+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49606169047
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f1d1953cae6ca7a34675d987f118ec950970afc3 (atomic ledger/results publication)
**Ledger generation:** 4275 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09924 | 111.155 | 95.447 | +9.05% | +0.14% | 2.62x | 9.1 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.134 | 87.670 | 69.348 | +7.24% | +0.66% | 3.65x | 14.0 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | LINK/USD | 6.97156 | 77.767 | 61.877 | +1.19% | +0.18% | 10.31x | 2.9 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.07338 | 77.088 | 70.615 | +4.90% | +0.61% | 1.34x | 5.4 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 114.28 | 69.210 | 64.153 | +2.78% | +0.56% | 1.23x | 6.1 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.18 | 67.707 | 68.674 | +2.07% | +0.73% | 0.54x | 1.6 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1393.38 | 65.014 | 59.107 | +0.71% | +0.42% | 1.38x | 1.7 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ADA/USD | 0.12078 | 60.972 | 61.569 | +2.62% | +0.23% | 0.83x | 6.6 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03468 | 60.932 | 52.725 | +0.78% | +0.82% | 1.41x | 2.9 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZBCN/USD | 0.001386 | 57.881 | 62.299 | +6.62% | +0.44% | 0.34x | 29.0 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.74784 | 55.165 | 56.976 | +0.33% | +0.25% | 0.69x | 0.7 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | STRK/USD | 0.04383 | 51.409 | 60.887 | +3.54% | -1.00% | 0.55x | 20.5 | 2026-12-15T17:48:37.984119+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.447 | 0.09924 | +0.14% | 2.62x |
| 2 | CC/USD | 70.615 | 0.07338 | +0.61% | 1.34x |
| 3 | LIGHTER/USD | 69.348 | 2.134 | +0.66% | 3.65x |
| 4 | HYPE/USD | 68.674 | 62.18 | +0.73% | 0.54x |
| 5 | QNT/USD | 64.153 | 114.28 | +0.56% | 1.23x |
| 6 | ZBCN/USD | 62.299 | 0.001386 | +0.44% | 0.34x |
| 7 | LINK/USD | 61.877 | 6.97156 | +0.18% | 10.31x |
| 8 | ADA/USD | 61.569 | 0.12078 | +0.23% | 0.83x |
| 9 | STRK/USD | 60.887 | 0.04383 | -1.00% | 0.55x |
| 10 | ETH/USD | 59.107 | 1393.38 | +0.42% | 1.38x |
| 11 | XRP/USD | 56.976 | 0.74784 | +0.25% | 0.69x |
| 12 | NIGHT/USD | 52.725 | 0.03468 | +0.82% | 1.41x |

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

- Persisted scans: 4275; predictions: 41212; observations: 2585371.
- Matured sampled outcomes across 1/6/24/48h: 122069; gap abstentions: 38039. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49606169047 · **Generation:** 4275 · **Legacy run:** 49606169047
**Main quote time:** 2026-12-15T17:48:45.111031+00:00 · **Legacy report time:** 2026-12-15T17:49:11.971540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09924 | 111.16 | +0.14% | 2.62x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.134 | 87.67 | +0.66% | 3.65x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 3 | LINK/USD | 6.97156 | 77.77 | +0.18% | 10.31x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.07338 | 77.09 | +0.61% | 1.34x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD ⭐ | 114.28 | 69.21 | +0.56% | 1.23x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 62.18 | 67.71 | +0.73% | 0.54x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1393.38 | 65.01 | +0.42% | 1.38x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | ADA/USD | 0.12078 | 60.97 | +0.23% | 0.83x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD | 0.03468 | 60.93 | +0.82% | 1.41x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | ZBCN/USD | 0.001386 | 57.88 | +0.44% | 0.34x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 11 | XRP/USD | 0.74784 | 55.16 | +0.25% | 0.69x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | STRK/USD | 0.04383 | 51.41 | -1.00% | 0.55x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09891 | 91.89 | +0.14% | 2.62x | 12085 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.07336 | 78.61 | +0.61% | 1.34x | 7367 | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | LIGHTER/USD ⭐ | 2.143 | 74.38 | +0.66% | 3.65x | 1868 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 4 | QNT/USD ⭐ | 114.28 | 69.57 | +0.56% | 1.23x | 7453 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, LIGHTER/USD, CC/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
