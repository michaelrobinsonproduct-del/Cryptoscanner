# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T13:24:32.171171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47342643860
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 022852922f4ce1b0c34041b61fd3718715e0e8b1 (atomic ledger/results publication)
**Ledger generation:** 3003 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.104 | 91.592 | 93.266 | +10.67% | +0.09% | 0.79x | 13.5 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.03526 | 74.441 | 70.016 | +3.16% | +1.04% | 0.92x | 14.2 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRX/USD | 0.284203 | 66.054 | 50.030 | +0.66% | +0.20% | 2.96x | 1.2 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.6724 | 40.739 | 51.637 | +4.22% | -1.17% | 0.49x | 22.1 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | PUMP/USD | 0.002614 | 38.035 | 44.132 | +0.69% | +0.58% | 0.10x | 11.5 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | MEGA/USD | 0.03771 | 30.233 | 38.492 | +2.39% | +0.16% | 0.09x | 18.5 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | DCR/USD | 9.872 | 27.434 | 35.805 | +0.71% | +0.04% | 0.14x | 1.0 | 2026-12-04T13:24:25.625296+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.266 | 0.104 | +0.09% | 0.79x |
| 2 | STRK/USD | 70.016 | 0.03526 | +1.04% | 0.92x |
| 3 | PIEVERSE/USD | 51.637 | 2.6724 | -1.17% | 0.49x |
| 4 | TRX/USD | 50.030 | 0.284203 | +0.20% | 2.96x |
| 5 | PUMP/USD | 44.132 | 0.002614 | +0.58% | 0.10x |
| 6 | MEGA/USD | 38.492 | 0.03771 | +0.16% | 0.09x |
| 7 | DCR/USD | 35.805 | 9.872 | +0.04% | 0.14x |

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

- Persisted scans: 3003; predictions: 27376; observations: 1821619.
- Matured sampled outcomes across 1/6/24/48h: 75264; gap abstentions: 29946. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47342643860 · **Generation:** 3003 · **Legacy run:** 47342643860
**Main quote time:** 2026-12-04T13:24:32.171171+00:00 · **Legacy report time:** 2026-12-04T13:25:00.150540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.104 | 91.59 | +0.09% | 0.79x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD | 0.03526 | 74.44 | +1.04% | 0.92x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 3 | TRX/USD ⭐ | 0.284203 | 66.05 | +0.20% | 2.96x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | PIEVERSE/USD | 2.6724 | 40.74 | -1.17% | 0.49x | WEAK 15/100 | EXTREME 97/100 | Do nothing |
| 5 | PUMP/USD | 0.002614 | 38.04 | +0.58% | 0.10x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | MEGA/USD | 0.03771 | 30.23 | +0.16% | 0.09x | WEAK 30/100 | EXTREME 88/100 | Do nothing |
| 7 | DCR/USD | 9.872 | 27.43 | +0.04% | 0.14x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.284065 | 59.59 | +0.20% | 2.96x | 5568 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
