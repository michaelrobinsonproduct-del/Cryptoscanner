# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T12:09:04.691348+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46260372505
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f3fa310d203285d9fe1e2bd16df116364668167d (atomic ledger/results publication)
**Ledger generation:** 2298 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05331 | 74.043 | 58.949 | +1.23% | +0.02% | 4.17x | 9.4 | 2026-11-29T12:08:58.623272+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 9.13896 | 64.452 | 50.264 | +1.10% | -0.16% | 3.39x | 4.0 | 2026-11-29T12:08:58.623272+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.404e-06 | 63.291 | 46.957 | +0.83% | +0.27% | 2.56x | 5.9 | 2026-11-29T12:08:58.623272+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00949 | 36.283 | 24.858 | +0.64% | -0.32% | 2.30x | 21.1 | 2026-11-29T12:08:58.623272+00:00 | Not calibrated | WEAK 38/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | XDC/USD | 0.02521 | 28.288 | 24.320 | +0.44% | +0.36% | 1.22x | 19.8 | 2026-11-29T12:08:58.623272+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 58.949 | 0.05331 | +0.02% | 4.17x |
| 2 | LINK/USD | 50.264 | 9.13896 | -0.16% | 3.39x |
| 3 | PEPE/USD | 46.957 | 3.404e-06 | +0.27% | 2.56x |
| 4 | MON/USD | 24.858 | 0.00949 | -0.32% | 2.30x |
| 5 | XDC/USD | 24.320 | 0.02521 | +0.36% | 1.22x |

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

- Persisted scans: 2298; predictions: 20024; observations: 1391896.
- Matured sampled outcomes across 1/6/24/48h: 50695; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46260372505 · **Generation:** 2298 · **Legacy run:** 46260372505
**Main quote time:** 2026-11-29T12:09:04.691348+00:00 · **Legacy report time:** 2026-11-29T12:09:51.302997+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05331 | 74.04 | +0.02% | 4.17x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD | 9.13896 | 64.45 | -0.16% | 3.39x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.404e-06 | 63.29 | +0.27% | 2.56x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | MON/USD | 0.00949 | 36.28 | -0.32% | 2.30x | WEAK 38/100 | EXTREME 85/100 | Do nothing |
| 5 | XDC/USD | 0.02521 | 28.29 | +0.36% | 1.22x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 722.1 | 50.48 | +0.23% | 3.28x | 16777 | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.407e-06 | 48.54 | +0.27% | 2.56x | 5361 | STRONG 84/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
