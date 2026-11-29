# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T07:20:27.284087+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46237079877
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8b2dc231d3c932dd70f3cce6b7ca85e8e6a76ec5 (atomic ledger/results publication)
**Ledger generation:** 2269 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05581 | 106.090 | 93.289 | +5.98% | +0.30% | 2.13x | 7.2 | 2026-11-29T07:20:22.221746+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SENT/USD | 0.025705 | 62.583 | 44.038 | +1.96% | +0.71% | 4.88x | 1.6 | 2026-11-29T07:20:22.221746+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LINK/USD | 9.24064 | 51.904 | 56.366 | +2.22% | +0.09% | 0.51x | 5.0 | 2026-11-29T07:20:22.221746+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 70.74 | 51.589 | 56.875 | +0.37% | +0.14% | 0.40x | 1.4 | 2026-11-29T07:20:22.221746+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TREAD/USD | 1.3276 | 31.331 | 57.484 | +3.78% | -3.98% | 0.38x | 0.8 | 2026-11-29T07:20:22.221746+00:00 | Not calibrated | WEAK 21/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.300277 | 28.276 | 35.581 | +0.27% | -0.03% | 0.28x | 1.1 | 2026-11-29T07:20:22.221746+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.289 | 0.05581 | +0.30% | 2.13x |
| 2 | TREAD/USD | 57.484 | 1.3276 | -3.98% | 0.38x |
| 3 | SOL/USD | 56.875 | 70.74 | +0.14% | 0.40x |
| 4 | LINK/USD | 56.366 | 9.24064 | +0.09% | 0.51x |
| 5 | SENT/USD | 44.038 | 0.025705 | +0.71% | 4.88x |
| 6 | TRX/USD | 35.581 | 0.300277 | -0.03% | 0.28x |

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

- Persisted scans: 2269; predictions: 19904; observations: 1374235.
- Matured sampled outcomes across 1/6/24/48h: 49780; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46237079877 · **Generation:** 2269 · **Legacy run:** 46237079877
**Main quote time:** 2026-11-29T07:20:27.284087+00:00 · **Legacy report time:** 2026-11-29T07:21:27.690860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05581 | 106.09 | +0.30% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.025705 | 62.58 | +0.71% | 4.88x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 3 | LINK/USD | 9.24064 | 51.90 | +0.09% | 0.51x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 70.74 | 51.59 | +0.14% | 0.40x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | TREAD/USD | 1.3276 | 31.33 | -3.98% | 0.38x | WEAK 21/100 | EXTREME 92/100 | Do nothing |
| 6 | TRX/USD | 0.300277 | 28.28 | -0.03% | 0.28x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0558 | 90.43 | +0.30% | 2.13x | 23283 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.025705 | 60.35 | +0.71% | 4.88x | 4897 | STRONG 95/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
