# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T09:08:20.775895+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46245595042
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6594aaa9958c7938bfe5ce668b09956ba59f6d40 (atomic ledger/results publication)
**Ledger generation:** 2280 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05659 | 90.798 | 96.461 | +7.46% | -0.96% | 0.92x | 7.1 | 2026-11-29T09:08:18.433174+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | LINK/USD | 9.15531 | 40.724 | 50.691 | +1.28% | -0.23% | 0.12x | 4.4 | 2026-11-29T09:08:18.433174+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | FUN/USD | 0.01028 | 25.592 | 33.183 | +1.68% | -0.29% | 0.39x | 19.5 | 2026-11-29T09:08:18.433174+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.02537 | 22.453 | 31.843 | +0.63% | -1.03% | 0.58x | 7.5 | 2026-11-29T09:08:18.433174+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | MON/USD | 0.00948 | 17.588 | 24.001 | +0.53% | +0.21% | 0.25x | 21.1 | 2026-11-29T09:08:18.433174+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 96.461 | 0.05659 | -0.96% | 0.92x |
| 2 | LINK/USD | 50.691 | 9.15531 | -0.23% | 0.12x |
| 3 | FUN/USD | 33.183 | 0.01028 | -0.29% | 0.39x |
| 4 | SENT/USD | 31.843 | 0.02537 | -1.03% | 0.58x |
| 5 | MON/USD | 24.001 | 0.00948 | +0.21% | 0.25x |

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

- Persisted scans: 2280; predictions: 19965; observations: 1380934.
- Matured sampled outcomes across 1/6/24/48h: 50146; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46245595042 · **Generation:** 2280 · **Legacy run:** 46245595042
**Main quote time:** 2026-11-29T09:08:20.775895+00:00 · **Legacy report time:** 2026-11-29T09:09:03.525530+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05659 | 90.80 | -0.96% | 0.92x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | LINK/USD | 9.15531 | 40.72 | -0.23% | 0.12x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | FUN/USD | 0.01028 | 25.59 | -0.29% | 0.39x | WEAK 13/100 | EXTREME 94/100 | Do nothing |
| 4 | SENT/USD | 0.02537 | 22.45 | -1.03% | 0.58x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 5 | MON/USD | 0.00948 | 17.59 | +0.21% | 0.25x | WEAK 29/100 | EXTREME 94/100 | Do nothing |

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
