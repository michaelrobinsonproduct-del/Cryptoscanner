# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T20:31:37.138656+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46506676074
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5e7494994d9d3728ebb4c27ab9d959c82cadd8a7 (atomic ledger/results publication)
**Ledger generation:** 2490 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BASED/USD | 0.04252 | 63.898 | 65.325 | +7.95% | +0.86% | 0.43x | 21.2 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |
| 2 | TRUMP/USD | 0.739 | 62.690 | 58.591 | +4.23% | -0.52% | 1.67x | 13.5 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ZEC/USD | 764.44 | 60.498 | 65.002 | +1.87% | -0.52% | 0.81x | 6.2 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.01653 | 56.770 | 60.693 | +5.42% | -0.84% | 1.03x | 18.1 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | XDG/USD | 0.0576356 | 50.376 | 55.852 | +0.35% | -0.01% | 0.46x | 1.5 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.06946 | 31.617 | 30.328 | +1.09% | +1.11% | 0.58x | 17.3 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.6365 | 31.265 | 37.190 | +0.92% | +0.25% | 0.28x | 4.7 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AAVE/USD | 92.25 | 26.978 | 37.306 | +0.70% | -0.27% | 0.10x | 7.6 | 2026-11-30T20:31:30.034184+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BASED/USD | 65.325 | 0.04252 | +0.86% | 0.43x |
| 2 | ZEC/USD | 65.002 | 764.44 | -0.52% | 0.81x |
| 3 | 2Z/USD | 60.693 | 0.01653 | -0.84% | 1.03x |
| 4 | TRUMP/USD | 58.591 | 0.739 | -0.52% | 1.67x |
| 5 | XDG/USD | 55.852 | 0.0576356 | -0.01% | 0.46x |
| 6 | AAVE/USD | 37.306 | 92.25 | -0.27% | 0.10x |
| 7 | DOT/USD | 37.190 | 0.6365 | +0.25% | 0.28x |
| 8 | SYRUP/USD | 30.328 | 0.06946 | +1.11% | 0.58x |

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

- Persisted scans: 2490; predictions: 22195; observations: 1508848.
- Matured sampled outcomes across 1/6/24/48h: 57837; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46506676074 · **Generation:** 2490 · **Legacy run:** 46506676074
**Main quote time:** 2026-11-30T20:31:37.138656+00:00 · **Legacy report time:** 2026-11-30T20:32:39.201961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD | 0.04252 | 63.90 | +0.86% | 0.43x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |
| 2 | TRUMP/USD | 0.739 | 62.69 | -0.52% | 1.67x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD | 764.44 | 60.50 | -0.52% | 0.81x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | 2Z/USD | 0.01653 | 56.77 | -0.84% | 1.03x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | XDG/USD | 0.0576356 | 50.38 | -0.01% | 0.46x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SYRUP/USD | 0.06946 | 31.62 | +1.11% | 0.58x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 7 | DOT/USD | 0.6365 | 31.26 | +0.25% | 0.28x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 8 | AAVE/USD | 92.25 | 26.98 | -0.27% | 0.10x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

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
