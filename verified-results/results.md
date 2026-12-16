# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T09:30:03.741322+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49763483359
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0302fd4202182b88ed16b4a877b2d87ada396765 (atomic ledger/results publication)
**Ledger generation:** 4364 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 11s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 149.1777 | 86.161 | 73.304 | +3.30% | -0.43% | 8.08x | 9.6 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 41.71 | 80.936 | 71.562 | +2.71% | +0.10% | 1.89x | 4.8 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.48 | 76.316 | 69.789 | +2.34% | -0.55% | 1.93x | 3.1 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8111 | 73.888 | 73.372 | +7.01% | +0.55% | 0.78x | 11.1 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | VVV/USD | 23.947 | 70.098 | 73.556 | +4.04% | -0.20% | 0.76x | 7.9 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 55.07 | 64.786 | 57.285 | +0.46% | -0.58% | 2.04x | 1.8 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZBCN/USD | 0.001491 | 54.118 | 65.657 | +6.96% | -0.93% | 0.31x | 26.8 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | XMR/USD | 353.75 | 53.567 | 57.959 | +1.27% | -0.14% | 0.63x | 11.9 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5409 | 53.330 | 44.440 | +1.37% | -0.24% | 2.01x | 1.8 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TRX/USD | 0.281343 | 51.264 | 46.716 | +0.93% | -0.14% | 1.53x | 1.3 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.522e-06 | 49.190 | 55.369 | +1.88% | +0.03% | 0.37x | 2.8 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BCH/USD | 179.1 | 47.748 | 35.024 | +0.41% | -0.46% | 48.92x | 3.9 | 2026-12-16T09:29:52.788288+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.556 | 23.947 | -0.20% | 0.76x |
| 2 | TRUMP/USD | 73.372 | 0.8111 | +0.55% | 0.78x |
| 3 | TAO/USD | 73.304 | 149.1777 | -0.43% | 8.08x |
| 4 | LTC/USD | 71.562 | 41.71 | +0.10% | 1.89x |
| 5 | HYPE/USD | 69.789 | 63.48 | -0.55% | 1.93x |
| 6 | ZBCN/USD | 65.657 | 0.001491 | -0.93% | 0.31x |
| 7 | XMR/USD | 57.959 | 353.75 | -0.14% | 0.63x |
| 8 | SOL/USD | 57.285 | 55.07 | -0.58% | 2.04x |
| 9 | PEPE/USD | 55.369 | 3.522e-06 | +0.03% | 0.37x |
| 10 | TRX/USD | 46.716 | 0.281343 | -0.14% | 1.53x |
| 11 | DOT/USD | 44.440 | 0.5409 | -0.24% | 2.01x |
| 12 | BCH/USD | 35.024 | 179.1 | -0.46% | 48.92x |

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

- Persisted scans: 4364; predictions: 42262; observations: 2638429.
- Matured sampled outcomes across 1/6/24/48h: 124217; gap abstentions: 39605. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49763483359 · **Generation:** 4364 · **Legacy run:** 49763483359
**Main quote time:** 2026-12-16T09:30:03.741322+00:00 · **Legacy report time:** 2026-12-16T09:30:40.955650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 149.1777 | 86.16 | -0.43% | 8.08x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 41.71 | 80.94 | +0.10% | 1.89x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 63.48 | 76.32 | -0.55% | 1.93x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | TRUMP/USD | 0.8111 | 73.89 | +0.55% | 0.78x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 5 | VVV/USD | 23.947 | 70.10 | -0.20% | 0.76x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 55.07 | 64.79 | -0.58% | 2.04x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | ZBCN/USD | 0.001491 | 54.12 | -0.93% | 0.31x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 8 | XMR/USD | 353.75 | 53.57 | -0.14% | 0.63x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | DOT/USD | 0.5409 | 53.33 | -0.24% | 2.01x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 10 | TRX/USD | 0.281343 | 51.26 | -0.14% | 1.53x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD | 3.522e-06 | 49.19 | +0.03% | 0.37x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | BCH/USD | 179.1 | 47.75 | -0.46% | 48.92x | MODERATE 54/100 | HIGH 66/100 | Watch |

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
