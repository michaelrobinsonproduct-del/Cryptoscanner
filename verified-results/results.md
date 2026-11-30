# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T19:06:00.870048+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46490305777
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b9309cfd6291b3fe6ea1a62fa679ada6264d5b60 (atomic ledger/results publication)
**Ledger generation:** 2482 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.005689 | 78.363 | 62.224 | +5.12% | +0.23% | 3.38x | 10.6 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | STRONG 89/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 772.82 | 76.043 | 74.471 | +2.98% | -0.51% | 1.41x | 2.8 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BASED/USD | 0.04337 | 72.580 | 64.247 | +10.10% | -0.30% | 1.98x | 23.1 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | 2Z/USD | 0.01698 | 60.967 | 70.827 | +8.29% | -1.68% | 0.85x | 11.8 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04872 | 57.721 | 59.644 | +3.99% | -0.33% | 0.97x | 8.2 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.06964 | 51.976 | 38.621 | +1.35% | -0.33% | 3.40x | 4.3 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0576212 | 47.506 | 55.632 | +0.32% | -0.49% | 0.43x | 0.2 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.741 | 46.880 | 59.305 | +4.51% | -1.32% | 0.42x | 16.2 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 23/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.092249 | 33.925 | 36.884 | +1.08% | -0.22% | 0.81x | 6.1 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | AAVE/USD | 92.58 | 32.801 | 40.895 | +1.06% | -0.12% | 0.25x | 4.3 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6389 | 32.658 | 41.396 | +1.30% | -0.28% | 0.27x | 1.6 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 3.622e-06 | 27.381 | 33.375 | +0.92% | -0.14% | 0.47x | 11.0 | 2026-11-30T19:05:51.495098+00:00 | Not calibrated | WEAK 14/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 74.471 | 772.82 | -0.51% | 1.41x |
| 2 | 2Z/USD | 70.827 | 0.01698 | -1.68% | 0.85x |
| 3 | BASED/USD | 64.247 | 0.04337 | -0.30% | 1.98x |
| 4 | SPACE/USD | 62.224 | 0.005689 | +0.23% | 3.38x |
| 5 | SKY/USD | 59.644 | 0.04872 | -0.33% | 0.97x |
| 6 | TRUMP/USD | 59.305 | 0.741 | -1.32% | 0.42x |
| 7 | XDG/USD | 55.632 | 0.0576212 | -0.49% | 0.43x |
| 8 | DOT/USD | 41.396 | 0.6389 | -0.28% | 0.27x |
| 9 | AAVE/USD | 40.895 | 92.58 | -0.12% | 0.25x |
| 10 | SYRUP/USD | 38.621 | 0.06964 | -0.33% | 3.40x |
| 11 | CAP/USD | 36.884 | 0.092249 | -0.22% | 0.81x |
| 12 | SHIB/USD | 33.375 | 3.622e-06 | -0.14% | 0.47x |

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

- Persisted scans: 2482; predictions: 22122; observations: 1503968.
- Matured sampled outcomes across 1/6/24/48h: 57482; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46490305777 · **Generation:** 2482 · **Legacy run:** 46490305777
**Main quote time:** 2026-11-30T19:06:00.870048+00:00 · **Legacy report time:** 2026-11-30T19:07:08.754015+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005689 | 78.36 | +0.23% | 3.38x | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 2 | ZEC/USD | 772.82 | 76.04 | -0.51% | 1.41x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | BASED/USD | 0.04337 | 72.58 | -0.30% | 1.98x | MODERATE 46/100 | EXTREME 85/100 | Do nothing |
| 4 | 2Z/USD | 0.01698 | 60.97 | -1.68% | 0.85x | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | SKY/USD | 0.04872 | 57.72 | -0.33% | 0.97x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | SYRUP/USD | 0.06964 | 51.98 | -0.33% | 3.40x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 7 | XDG/USD | 0.0576212 | 47.51 | -0.49% | 0.43x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRUMP/USD | 0.741 | 46.88 | -1.32% | 0.42x | WEAK 23/100 | EXTREME 91/100 | Do nothing |
| 9 | CAP/USD | 0.092249 | 33.93 | -0.22% | 0.81x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | AAVE/USD | 92.58 | 32.80 | -0.12% | 0.25x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | DOT/USD | 0.6389 | 32.66 | -0.28% | 0.27x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | SHIB/USD | 3.622e-06 | 27.38 | -0.14% | 0.47x | WEAK 14/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005698 | 79.68 | +0.23% | 3.38x | 4311 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
