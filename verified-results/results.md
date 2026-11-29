# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T05:18:16.980723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46228276146
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 95253e13e77691dd1af0c18ad748e537aa9e9b84 (atomic ledger/results publication)
**Ledger generation:** 2256 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05686 | 88.512 | 94.727 | +7.98% | -0.58% | 0.67x | 10.5 | 2026-11-29T05:18:10.704308+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | LINK/USD | 9.15074 | 60.241 | 49.931 | +1.23% | +0.14% | 1.96x | 2.0 | 2026-11-29T05:18:10.704308+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRX/USD | 0.300639 | 49.648 | 38.790 | +0.39% | +0.47% | 1.85x | 1.4 | 2026-11-29T05:18:10.704308+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 724 | 49.249 | 57.847 | +0.66% | +0.10% | 0.09x | 3.6 | 2026-11-29T05:18:10.704308+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | WLD/USD | 0.241 | 32.023 | 33.515 | +0.42% | +0.33% | 0.68x | 4.2 | 2026-11-29T05:18:10.704308+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 94.727 | 0.05686 | -0.58% | 0.67x |
| 2 | ZEC/USD | 57.847 | 724 | +0.10% | 0.09x |
| 3 | LINK/USD | 49.931 | 9.15074 | +0.14% | 1.96x |
| 4 | TRX/USD | 38.790 | 0.300639 | +0.47% | 1.85x |
| 5 | WLD/USD | 33.515 | 0.241 | +0.33% | 0.68x |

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

- Persisted scans: 2256; predictions: 19817; observations: 1366318.
- Matured sampled outcomes across 1/6/24/48h: 49417; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46228276146 · **Generation:** 2256 · **Legacy run:** 46228276146
**Main quote time:** 2026-11-29T05:18:16.980723+00:00 · **Legacy report time:** 2026-11-29T05:19:07.751627+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05686 | 88.51 | -0.58% | 0.67x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 2 | LINK/USD ⭐ | 9.15074 | 60.24 | +0.14% | 1.96x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD ⭐ | 0.300639 | 49.65 | +0.47% | 1.85x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 724 | 49.25 | +0.10% | 0.09x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | WLD/USD | 0.241 | 32.02 | +0.33% | 0.68x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.15074 | 58.54 | +0.14% | 1.96x | 4383 | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | TRX/USD ⭐ | 0.300571 | 44.65 | +0.47% | 1.85x | 3654 | STRONG 77/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 26.032 | 44.50 | +0.88% | 3.83x | 5971 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
