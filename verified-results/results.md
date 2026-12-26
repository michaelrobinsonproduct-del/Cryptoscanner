# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T16:13:07.597846+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51972483718
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b67e6bd8601efc82bdcc9c8b05235fe72e2d8727 (atomic ledger/results publication)
**Ledger generation:** 5489 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 177.9394 | 59.356 | 67.950 | +2.42% | -0.16% | 0.22x | 8.0 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00917 | 57.259 | 59.611 | +6.63% | +0.11% | 0.71x | 32.8 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | VVV/USD | 33.062 | 47.573 | 45.297 | +1.90% | -0.29% | 1.37x | 8.5 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CAP/USD | 0.107283 | 44.778 | 45.671 | +2.39% | -0.47% | 1.15x | 20.2 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.08982 | 41.624 | 43.864 | +1.25% | +0.11% | 0.72x | 5.6 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | AI/USD | 0.01201 | 38.611 | 28.145 | +0.76% | -0.91% | 3.21x | 16.7 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | DCR/USD | 7.704 | 37.117 | 37.193 | +1.30% | +0.17% | 0.91x | 5.2 | 2026-12-26T16:13:02.732717+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 67.950 | 177.9394 | -0.16% | 0.22x |
| 2 | FUN/USD | 59.611 | 0.00917 | +0.11% | 0.71x |
| 3 | CAP/USD | 45.671 | 0.107283 | -0.47% | 1.15x |
| 4 | VVV/USD | 45.297 | 33.062 | -0.29% | 1.37x |
| 5 | CC/USD | 43.864 | 0.08982 | +0.11% | 0.72x |
| 6 | DCR/USD | 37.193 | 7.704 | +0.17% | 0.91x |
| 7 | AI/USD | 28.145 | 0.01201 | -0.91% | 3.21x |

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

- Persisted scans: 5489; predictions: 53154; observations: 3314675.
- Matured sampled outcomes across 1/6/24/48h: 160194; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51972483718 · **Generation:** 5489 · **Legacy run:** 51972483718
**Main quote time:** 2026-12-26T16:13:07.597846+00:00 · **Legacy report time:** 2026-12-26T16:13:39.897964+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 177.9394 | 59.36 | -0.16% | 0.22x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 2 | FUN/USD | 0.00917 | 57.26 | +0.11% | 0.71x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 3 | VVV/USD | 33.062 | 47.57 | -0.29% | 1.37x | WEAK 44/100 | HIGH 66/100 | Watch |
| 4 | CAP/USD | 0.107283 | 44.78 | -0.47% | 1.15x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CC/USD | 0.08982 | 41.62 | +0.11% | 0.72x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 6 | AI/USD | 0.01201 | 38.61 | -0.91% | 3.21x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 7 | DCR/USD | 7.704 | 37.12 | +0.17% | 0.91x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |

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
