# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T13:05:01.287555+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47339392629
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8005006e91cb8f0c944841d002a5d56b286df5f3 (atomic ledger/results publication)
**Ledger generation:** 3001 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10362 | 82.188 | 92.776 | +10.27% | -2.38% | 1.13x | 14.4 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 2 | STRK/USD | 0.03476 | 64.507 | 61.128 | +1.70% | -2.32% | 3.70x | 11.5 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | TRX/USD | 0.283658 | 47.355 | 49.237 | +0.47% | +0.10% | 0.76x | 0.5 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002605 | 41.082 | 42.273 | +0.35% | -0.61% | 1.19x | 11.5 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.8243 | 37.324 | 44.362 | +0.71% | -0.45% | 0.52x | 4.9 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ASTER/USD | 0.40322 | 31.853 | 36.845 | +0.35% | -0.85% | 0.92x | 9.2 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 21/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DCR/USD | 9.864 | 28.791 | 35.232 | +0.63% | +0.01% | 0.35x | 1.0 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.04596 | 27.350 | 33.893 | +0.55% | -0.35% | 0.52x | 6.5 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | MEGA/USD | 0.03769 | 21.722 | 32.931 | +2.34% | -0.40% | 0.08x | 29.2 | 2026-12-04T13:04:53.639213+00:00 | Not calibrated | WEAK 6/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.776 | 0.10362 | -2.38% | 1.13x |
| 2 | STRK/USD | 61.128 | 0.03476 | -2.32% | 3.70x |
| 3 | TRX/USD | 49.237 | 0.283658 | +0.10% | 0.76x |
| 4 | TRUMP/USD | 44.362 | 0.8243 | -0.45% | 0.52x |
| 5 | PUMP/USD | 42.273 | 0.002605 | -0.61% | 1.19x |
| 6 | ASTER/USD | 36.845 | 0.40322 | -0.85% | 0.92x |
| 7 | DCR/USD | 35.232 | 9.864 | +0.01% | 0.35x |
| 8 | XPL/USD | 33.893 | 0.04596 | -0.35% | 0.52x |
| 9 | MEGA/USD | 32.931 | 0.03769 | -0.40% | 0.08x |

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

- Persisted scans: 3001; predictions: 27360; observations: 1820431.
- Matured sampled outcomes across 1/6/24/48h: 75241; gap abstentions: 29922. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47339392629 · **Generation:** 3001 · **Legacy run:** 47339392629
**Main quote time:** 2026-12-04T13:05:01.287555+00:00 · **Legacy report time:** 2026-12-04T13:05:34.449171+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10362 | 82.19 | -2.38% | 1.13x | MODERATE 46/100 | VERY_HIGH 78/100 | Do nothing |
| 2 | STRK/USD | 0.03476 | 64.51 | -2.32% | 3.70x | MODERATE 57/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | TRX/USD ⭐ | 0.283658 | 47.35 | +0.10% | 0.76x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD | 0.002605 | 41.08 | -0.61% | 1.19x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | TRUMP/USD | 0.8243 | 37.32 | -0.45% | 0.52x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ASTER/USD | 0.40322 | 31.85 | -0.85% | 0.92x | WEAK 21/100 | HIGH 68/100 | Do nothing |
| 7 | DCR/USD | 9.864 | 28.79 | +0.01% | 0.35x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | XPL/USD | 0.04596 | 27.35 | -0.35% | 0.52x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | MEGA/USD | 0.03769 | 21.72 | -0.40% | 0.08x | WEAK 6/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.283838 | 51.73 | +0.29% | 1.12x | 5592 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
