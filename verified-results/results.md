# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T08:24:26.286753+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51285141132
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 80725ebc9d02c21af2cb7843f21e0de0530dac9c (atomic ledger/results publication)
**Ledger generation:** 5130 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.75598 | 58.013 | 39.566 | +1.22% | +1.19% | 2.25x | 26.1 | 2026-12-23T08:24:21.625879+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 30.11 | 55.982 | 62.953 | +1.85% | -0.11% | 0.36x | 9.0 | 2026-12-23T08:24:21.625879+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | TRX/USD | 0.284086 | 49.416 | 44.409 | +0.40% | +0.05% | 1.47x | 0.9 | 2026-12-23T08:24:21.625879+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4839 | 38.657 | 36.430 | +0.26% | +0.42% | 1.01x | 5.4 | 2026-12-23T08:24:21.625879+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15733 | 28.318 | 38.473 | +0.33% | -0.22% | 0.10x | 16.5 | 2026-12-23T08:24:21.625879+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | JTO/USD | 0.15053 | 20.867 | 30.268 | +2.17% | -0.49% | 0.31x | 32.5 | 2026-12-23T08:24:21.625879+00:00 | Not calibrated | WEAK 5/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 62.953 | 30.11 | -0.11% | 0.36x |
| 2 | TRX/USD | 44.409 | 0.284086 | +0.05% | 1.47x |
| 3 | DGAI/USD | 39.566 | 0.75598 | +1.19% | 2.25x |
| 4 | ONDO/USD | 38.473 | 0.15733 | -0.22% | 0.10x |
| 5 | PEARL/USD | 36.430 | 1.4839 | +0.42% | 1.01x |
| 6 | JTO/USD | 30.268 | 0.15053 | -0.49% | 0.31x |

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

- Persisted scans: 5130; predictions: 49770; observations: 3098382.
- Matured sampled outcomes across 1/6/24/48h: 146170; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1032 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51285141132 · **Generation:** 5130 · **Legacy run:** 51285141132
**Main quote time:** 2026-12-23T08:24:26.286753+00:00 · **Legacy report time:** 2026-12-23T08:25:18.034776+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.75598 | 58.01 | +1.19% | 2.25x | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 30.11 | 55.98 | -0.11% | 0.36x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | TRX/USD ⭐ | 0.284086 | 49.42 | +0.05% | 1.47x | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | PEARL/USD | 1.4839 | 38.66 | +0.42% | 1.01x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 5 | ONDO/USD | 0.15733 | 28.32 | -0.22% | 0.10x | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | JTO/USD | 0.15053 | 20.87 | -0.49% | 0.31x | WEAK 5/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.284112 | 53.75 | +0.05% | 2.95x | 4754 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
