# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T18:55:11.327013+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46488527353
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c924c42f2e5a81287e32016389828da316db925f (atomic ledger/results publication)
**Ledger generation:** 2481 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 776.58 | 91.720 | 76.700 | +3.49% | +0.59% | 2.21x | 5.4 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.755 | 82.707 | 69.620 | +6.49% | -0.38% | 4.47x | 22.5 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | SPACE/USD | 0.005707 | 74.995 | 64.577 | +5.45% | +0.51% | 1.79x | 10.5 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | SKY/USD | 0.0489 | 69.119 | 62.364 | +4.38% | +0.00% | 1.68x | 8.2 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 5 | 2Z/USD | 0.01722 | 63.163 | 62.212 | +9.82% | +0.00% | 1.10x | 29.1 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.9705 | 54.601 | 57.371 | +0.56% | +0.43% | 0.51x | 3.0 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0578966 | 53.619 | 58.617 | +0.80% | +0.09% | 0.46x | 1.2 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | AVAX/USD | 6.408 | 44.568 | 44.568 | +0.34% | +0.11% | 0.95x | 4.7 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DOT/USD | 0.6406 | 36.194 | 43.251 | +1.57% | +0.06% | 0.26x | 1.6 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | CC/USD | 0.07454 | 32.510 | 34.843 | +0.26% | +0.40% | 0.56x | 2.7 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | WIF/USD | 0.1372 | 32.260 | 30.852 | +0.51% | -0.15% | 1.21x | 7.3 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.092166 | 32.200 | 36.221 | +0.99% | +0.08% | 0.56x | 6.1 | 2026-11-30T18:55:02.835893+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.700 | 776.58 | +0.59% | 2.21x |
| 2 | TRUMP/USD | 69.620 | 0.755 | -0.38% | 4.47x |
| 3 | SPACE/USD | 64.577 | 0.005707 | +0.51% | 1.79x |
| 4 | SKY/USD | 62.364 | 0.0489 | +0.00% | 1.68x |
| 5 | 2Z/USD | 62.212 | 0.01722 | +0.00% | 1.10x |
| 6 | XDG/USD | 58.617 | 0.0578966 | +0.09% | 0.46x |
| 7 | NEAR/USD | 57.371 | 2.9705 | +0.43% | 0.51x |
| 8 | AVAX/USD | 44.568 | 6.408 | +0.11% | 0.95x |
| 9 | DOT/USD | 43.251 | 0.6406 | +0.06% | 0.26x |
| 10 | CAP/USD | 36.221 | 0.092166 | +0.08% | 0.56x |
| 11 | CC/USD | 34.843 | 0.07454 | +0.40% | 0.56x |
| 12 | WIF/USD | 30.852 | 0.1372 | -0.15% | 1.21x |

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

- Persisted scans: 2481; predictions: 22110; observations: 1503358.
- Matured sampled outcomes across 1/6/24/48h: 57443; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46488527353 · **Generation:** 2481 · **Legacy run:** 46488527353
**Main quote time:** 2026-11-30T18:55:11.327013+00:00 · **Legacy report time:** 2026-11-30T18:56:18.861146+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 776.58 | 91.72 | +0.59% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD | 0.755 | 82.71 | -0.38% | 4.47x | MODERATE 61/100 | VERY_HIGH 78/100 | Watch |
| 3 | SPACE/USD ⭐ | 0.005707 | 75.00 | +0.51% | 1.79x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | SKY/USD | 0.0489 | 69.12 | +0.00% | 1.68x | STRONG 70/100 | HIGH 60/100 | Watch |
| 5 | 2Z/USD | 0.01722 | 63.16 | +0.00% | 1.10x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 6 | NEAR/USD | 2.9705 | 54.60 | +0.43% | 0.51x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0578966 | 53.62 | +0.09% | 0.46x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | AVAX/USD | 6.408 | 44.57 | +0.11% | 0.95x | WEAK 42/100 | HIGH 62/100 | Watch |
| 9 | DOT/USD | 0.6406 | 36.19 | +0.06% | 0.26x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 10 | CC/USD | 0.07454 | 32.51 | +0.40% | 0.56x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 11 | WIF/USD | 0.1372 | 32.26 | -0.15% | 1.21x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | CAP/USD | 0.092166 | 32.20 | +0.08% | 0.56x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 774.87 | 88.41 | +0.59% | 2.21x | 24851 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SPACE/USD ⭐ | 0.005706 | 75.68 | +0.51% | 1.79x | 4280 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 3 | ME/USD | 0.03344 | 71.71 | +0.09% | 2.13x | 2403 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
