# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T02:18:24.879502+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46214866522
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4d00a96ca4a2a42afda7008fa50eec29743adb94 (atomic ledger/results publication)
**Ledger generation:** 2238 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05466 | 73.622 | 78.837 | +3.80% | -0.26% | 0.61x | 5.5 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 725.03 | 55.793 | 59.612 | +0.81% | +0.48% | 0.38x | 2.1 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.49571 | 42.925 | 39.874 | +1.07% | +0.11% | 1.25x | 0.2 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.28944 | 40.758 | 41.448 | +1.11% | -0.35% | 1.10x | 4.5 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | BCH/USD | 212.79 | 36.228 | 41.196 | +0.64% | +0.12% | 0.44x | 2.3 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.06676 | 32.792 | 35.587 | +2.03% | +0.39% | 0.53x | 19.5 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | TEL/USD | 0.00232 | 31.883 | 24.592 | +0.91% | +0.48% | 1.49x | 25.9 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.392e-06 | 30.787 | 40.325 | +0.47% | -0.24% | 0.16x | 8.8 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SEI/USD | 0.0372 | 28.082 | 31.599 | +0.54% | +0.21% | 0.54x | 8.1 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | W/USD | 0.00871 | 20.172 | 22.109 | +0.35% | +0.46% | 0.58x | 23.0 | 2026-11-29T02:18:16.355177+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.837 | 0.05466 | -0.26% | 0.61x |
| 2 | ZEC/USD | 59.612 | 725.03 | +0.48% | 0.38x |
| 3 | ONDO/USD | 41.448 | 0.28944 | -0.35% | 1.10x |
| 4 | BCH/USD | 41.196 | 212.79 | +0.12% | 0.44x |
| 5 | PEPE/USD | 40.325 | 3.392e-06 | -0.24% | 0.16x |
| 6 | ASTER/USD | 39.874 | 0.49571 | +0.11% | 1.25x |
| 7 | SYRUP/USD | 35.587 | 0.06676 | +0.39% | 0.53x |
| 8 | SEI/USD | 31.599 | 0.0372 | +0.21% | 0.54x |
| 9 | TEL/USD | 24.592 | 0.00232 | +0.48% | 1.49x |
| 10 | W/USD | 22.109 | 0.00871 | +0.46% | 0.58x |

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

- Persisted scans: 2238; predictions: 19672; observations: 1355372.
- Matured sampled outcomes across 1/6/24/48h: 48710; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46214866522 · **Generation:** 2238 · **Legacy run:** 46214866522
**Main quote time:** 2026-11-29T02:18:24.879502+00:00 · **Legacy report time:** 2026-11-29T02:19:15.036795+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05466 | 73.62 | -0.26% | 0.61x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 725.03 | 55.79 | +0.48% | 0.38x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.49571 | 42.92 | +0.11% | 1.25x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 4 | ONDO/USD | 0.28944 | 40.76 | -0.35% | 1.10x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | BCH/USD | 212.79 | 36.23 | +0.12% | 0.44x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 6 | SYRUP/USD | 0.06676 | 32.79 | +0.39% | 0.53x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 7 | TEL/USD | 0.00232 | 31.88 | +0.48% | 1.49x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 8 | PEPE/USD | 3.392e-06 | 30.79 | -0.24% | 0.16x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SEI/USD | 0.0372 | 28.08 | +0.21% | 0.54x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 10 | W/USD | 0.00871 | 20.17 | +0.46% | 0.58x | WEAK 30/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.49571 | 50.04 | +0.11% | 1.25x | 2370 | MODERATE 60/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
