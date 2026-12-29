# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T01:52:16.748588+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52428173426
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ef7dd259ea65c8a01085f15e91e3a85a4edc6e92 (atomic ledger/results publication)
**Ledger generation:** 5738 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003549 | 75.678 | 56.694 | +1.57% | +0.85% | 2.47x | 8.5 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 37.495 | 73.812 | 67.183 | +2.12% | +0.50% | 1.41x | 5.3 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.24 | 58.126 | 57.630 | +0.48% | +0.17% | 0.96x | 1.4 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CC/USD | 0.08932 | 50.529 | 46.662 | +0.93% | -0.09% | 1.43x | 5.6 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10926 | 46.533 | 55.342 | +2.49% | +0.10% | 0.07x | 9.2 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1258 | 45.977 | 43.996 | +1.13% | +0.88% | 0.76x | 7.9 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 177.8093 | 44.670 | 53.444 | +0.33% | -0.17% | 0.21x | 7.8 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.0411 | 44.251 | 46.325 | +0.64% | +0.49% | 0.55x | 2.4 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04582 | 39.096 | 44.255 | +0.84% | -0.04% | 0.51x | 4.4 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PENDLE/USD | 1.029 | 36.610 | 23.068 | +0.29% | -0.29% | 3.90x | 19.5 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | STRK/USD | 0.05471 | 32.967 | 39.111 | +0.39% | +0.26% | 0.26x | 9.1 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.00318 | 29.849 | 31.417 | +0.28% | +0.09% | 0.80x | 6.3 | 2026-12-29T01:52:10.437482+00:00 | Not calibrated | WEAK 35/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.183 | 37.495 | +0.50% | 1.41x |
| 2 | HYPE/USD | 57.630 | 69.24 | +0.17% | 0.96x |
| 3 | PUMP/USD | 56.694 | 0.003549 | +0.85% | 2.47x |
| 4 | ALGO/USD | 55.342 | 0.10926 | +0.10% | 0.07x |
| 5 | TAO/USD | 53.444 | 177.8093 | -0.17% | 0.21x |
| 6 | CC/USD | 46.662 | 0.08932 | -0.09% | 1.43x |
| 7 | NIGHT/USD | 46.325 | 0.0411 | +0.49% | 0.55x |
| 8 | HBAR/USD | 44.255 | 0.04582 | -0.04% | 0.51x |
| 9 | ENA/USD | 43.996 | 0.1258 | +0.88% | 0.76x |
| 10 | STRK/USD | 39.111 | 0.05471 | +0.26% | 0.26x |
| 11 | PENGU/USD | 31.417 | 0.00318 | +0.09% | 0.80x |
| 12 | PENDLE/USD | 23.068 | 1.029 | -0.29% | 3.90x |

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

- Persisted scans: 5738; predictions: 54981; observations: 3465111.
- Matured sampled outcomes across 1/6/24/48h: 167765; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52428173426 · **Generation:** 5738 · **Legacy run:** 52428173426
**Main quote time:** 2026-12-29T01:52:16.748588+00:00 · **Legacy report time:** 2026-12-29T01:52:44.237024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003549 | 75.68 | +0.85% | 2.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 37.495 | 73.81 | +0.50% | 1.41x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 69.24 | 58.13 | +0.17% | 0.96x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 4 | CC/USD | 0.08932 | 50.53 | -0.09% | 1.43x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.10926 | 46.53 | +0.10% | 0.07x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 6 | ENA/USD | 0.1258 | 45.98 | +0.88% | 0.76x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 177.8093 | 44.67 | -0.17% | 0.21x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NIGHT/USD | 0.0411 | 44.25 | +0.49% | 0.55x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | HBAR/USD | 0.04582 | 39.10 | -0.04% | 0.51x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PENDLE/USD | 1.029 | 36.61 | -0.29% | 3.90x | WEAK 43/100 | VERY_HIGH 79/100 | Watch |
| 11 | STRK/USD | 0.05471 | 32.97 | +0.26% | 0.26x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | PENGU/USD | 0.00318 | 29.85 | +0.09% | 0.80x | WEAK 35/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.458 | 64.40 | +0.50% | 1.41x | 13991 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003544 | 59.55 | +0.85% | 2.47x | 7396 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
