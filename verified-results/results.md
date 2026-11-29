# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T01:08:20.033864+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46209447019
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2450ac101ebeda8bcb5b0cf9945e3b98e36efe31 (atomic ledger/results publication)
**Ledger generation:** 2231 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05354 | 74.192 | 64.226 | +1.67% | +0.62% | 1.69x | 1.9 | 2026-11-29T01:08:15.228323+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 43.88 | 53.567 | 47.940 | +0.25% | +0.41% | 1.36x | 4.6 | 2026-11-29T01:08:15.228323+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.06575 | 42.462 | 27.615 | +0.49% | -0.03% | 5.04x | 13.7 | 2026-11-29T01:08:15.228323+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.29149 | 41.838 | 43.246 | +1.83% | +1.43% | 0.15x | 9.6 | 2026-11-29T01:08:15.228323+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1366 | 35.309 | 34.636 | +0.96% | +0.22% | 0.96x | 7.3 | 2026-11-29T01:08:15.228323+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | GALA/USD | 0.001374 | 22.725 | 26.049 | +0.37% | +0.15% | 0.59x | 14.7 | 2026-11-29T01:08:15.228323+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 64.226 | 0.05354 | +0.62% | 1.69x |
| 2 | LTC/USD | 47.940 | 43.88 | +0.41% | 1.36x |
| 3 | ONDO/USD | 43.246 | 0.29149 | +1.43% | 0.15x |
| 4 | WIF/USD | 34.636 | 0.1366 | +0.22% | 0.96x |
| 5 | SYRUP/USD | 27.615 | 0.06575 | -0.03% | 5.04x |
| 6 | GALA/USD | 26.049 | 0.001374 | +0.15% | 0.59x |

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

- Persisted scans: 2231; predictions: 19604; observations: 1351116.
- Matured sampled outcomes across 1/6/24/48h: 48489; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46209447019 · **Generation:** 2231 · **Legacy run:** 46209447019
**Main quote time:** 2026-11-29T01:08:20.033864+00:00 · **Legacy report time:** 2026-11-29T01:09:15.842709+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05354 | 74.19 | +0.62% | 1.69x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 43.88 | 53.57 | +0.41% | 1.36x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | SYRUP/USD | 0.06575 | 42.46 | -0.03% | 5.04x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 4 | ONDO/USD | 0.29149 | 41.84 | +1.43% | 0.15x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 5 | WIF/USD | 0.1366 | 35.31 | +0.22% | 0.96x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 6 | GALA/USD | 0.001374 | 22.72 | +0.15% | 0.59x | WEAK 26/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0535 | 71.11 | +0.62% | 1.69x | 17080 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 43.91 | 50.03 | +0.41% | 1.36x | 11062 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD | 3.387e-06 | 35.98 | +0.18% | 1.74x | 4972 | MODERATE 53/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD | 0.04706 | 30.64 | +0.81% | 1.26x | 5841 | MODERATE 50/100 | HIGH 60/100 | Watch |

**Same-run overlap:** NIGHT/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
