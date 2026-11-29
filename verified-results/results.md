# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T04:48:00.918820+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46226119396
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 313cbb9314bbe8e3a56f3ea6535921a7c56fb31c (atomic ledger/results publication)
**Ledger generation:** 2253 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05727 | 96.085 | 99.127 | +8.75% | +0.56% | 0.41x | 1.7 | 2026-11-29T04:47:56.233536+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 723.97 | 71.164 | 57.887 | +0.66% | +0.12% | 2.27x | 3.5 | 2026-11-29T04:47:56.233536+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | FUN/USD | 0.01051 | 69.055 | 54.055 | +3.96% | +0.00% | 3.51x | 9.6 | 2026-11-29T04:47:56.233536+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 4 | LINK/USD | 9.15565 | 64.629 | 49.829 | +1.28% | +0.29% | 2.33x | 2.3 | 2026-11-29T04:47:56.233536+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TIA/USD | 0.3319 | 31.958 | 41.332 | +1.84% | -0.09% | 0.11x | 6.0 | 2026-11-29T04:47:56.233536+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 99.127 | 0.05727 | +0.56% | 0.41x |
| 2 | ZEC/USD | 57.887 | 723.97 | +0.12% | 2.27x |
| 3 | FUN/USD | 54.055 | 0.01051 | +0.00% | 3.51x |
| 4 | LINK/USD | 49.829 | 9.15565 | +0.29% | 2.33x |
| 5 | TIA/USD | 41.332 | 0.3319 | -0.09% | 0.11x |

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

- Persisted scans: 2253; predictions: 19800; observations: 1364492.
- Matured sampled outcomes across 1/6/24/48h: 49298; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46226119396 · **Generation:** 2253 · **Legacy run:** 46226119396
**Main quote time:** 2026-11-29T04:48:00.918820+00:00 · **Legacy report time:** 2026-11-29T04:48:42.502529+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05727 | 96.08 | +0.56% | 0.41x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD ⭐ | 723.97 | 71.16 | +0.12% | 2.27x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | FUN/USD | 0.01051 | 69.06 | +0.00% | 3.51x | STRONG 80/100 | HIGH 67/100 | Watch |
| 4 | LINK/USD ⭐ | 9.15565 | 64.63 | +0.29% | 2.33x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | TIA/USD | 0.3319 | 31.96 | -0.09% | 0.11x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 724.26 | 58.09 | +0.12% | 2.27x | 14598 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 9.14895 | 55.58 | +0.29% | 2.33x | 4313 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
