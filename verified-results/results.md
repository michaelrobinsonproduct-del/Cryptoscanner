# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T06:38:48.355385+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49736044925
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b681bbf23225622e75a6b58480f3ea39954240ee (atomic ledger/results publication)
**Ledger generation:** 4348 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.25 | 91.579 | 80.899 | +4.04% | +0.00% | 2.07x | 4.7 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZBCN/USD | 0.001505 | 91.287 | 74.914 | +7.96% | +0.40% | 2.44x | 6.6 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 63.25 | 80.368 | 67.976 | +1.97% | -0.52% | 3.28x | 1.6 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 150.7053 | 78.665 | 82.392 | +4.36% | -0.39% | 0.82x | 6.2 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8209 | 73.220 | 62.878 | +8.30% | -0.23% | 2.15x | 30.6 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | ETH/USD | 1393.31 | 72.894 | 62.146 | +1.03% | -0.85% | 2.73x | 0.1 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.527e-06 | 68.070 | 55.055 | +2.02% | -0.40% | 3.11x | 2.8 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 44373.2 | 63.185 | 57.117 | +0.30% | -0.72% | 1.97x | 0.0 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZEC/USD | 628.31 | 63.167 | 66.000 | +1.83% | -0.14% | 0.79x | 3.7 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XMR/USD | 358.14 | 60.554 | 69.064 | +2.53% | -0.68% | 0.49x | 7.3 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 55.37 | 54.457 | 61.120 | +1.00% | -0.34% | 0.51x | 1.8 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.569 | 53.477 | 48.615 | +1.44% | -0.48% | 1.73x | 1.8 | 2026-12-16T06:38:39.921133+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 82.392 | 150.7053 | -0.39% | 0.82x |
| 2 | LTC/USD | 80.899 | 42.25 | +0.00% | 2.07x |
| 3 | ZBCN/USD | 74.914 | 0.001505 | +0.40% | 2.44x |
| 4 | XMR/USD | 69.064 | 358.14 | -0.68% | 0.49x |
| 5 | HYPE/USD | 67.976 | 63.25 | -0.52% | 3.28x |
| 6 | ZEC/USD | 66.000 | 628.31 | -0.14% | 0.79x |
| 7 | TRUMP/USD | 62.878 | 0.8209 | -0.23% | 2.15x |
| 8 | ETH/USD | 62.146 | 1393.31 | -0.85% | 2.73x |
| 9 | SOL/USD | 61.120 | 55.37 | -0.34% | 0.51x |
| 10 | XBT/USD | 57.117 | 44373.2 | -0.72% | 1.97x |
| 11 | PEPE/USD | 55.055 | 3.527e-06 | -0.40% | 3.11x |
| 12 | AVAX/USD | 48.615 | 5.569 | -0.48% | 1.73x |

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

- Persisted scans: 4348; predictions: 42070; observations: 2628860.
- Matured sampled outcomes across 1/6/24/48h: 123839; gap abstentions: 39310. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49736044925 · **Generation:** 4348 · **Legacy run:** 49736044925
**Main quote time:** 2026-12-16T06:38:48.355385+00:00 · **Legacy report time:** 2026-12-16T06:39:14.091886+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 42.25 | 91.58 | +0.00% | 2.07x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ZBCN/USD ⭐ | 0.001505 | 91.29 | +0.40% | 2.44x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | HYPE/USD | 63.25 | 80.37 | -0.52% | 3.28x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 150.7053 | 78.67 | -0.39% | 0.82x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | TRUMP/USD | 0.8209 | 73.22 | -0.23% | 2.15x | MODERATE 57/100 | VERY_HIGH 78/100 | Watch |
| 6 | ETH/USD | 1393.31 | 72.89 | -0.85% | 2.73x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.527e-06 | 68.07 | -0.40% | 3.11x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 44373.2 | 63.19 | -0.72% | 1.97x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | ZEC/USD | 628.31 | 63.17 | -0.14% | 0.79x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | XMR/USD | 358.14 | 60.55 | -0.68% | 0.49x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 55.37 | 54.46 | -0.34% | 0.51x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.569 | 53.48 | -0.48% | 1.73x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD ⭐ | 0.001505 | 78.90 | +0.40% | 2.44x | 6918 | STRONG 99/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ZBCN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
