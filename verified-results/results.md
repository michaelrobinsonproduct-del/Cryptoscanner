# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T02:12:47.245198+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46558919552
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ec2175581f7414d66d00e60febc21e547ac667ca (atomic ledger/results publication)
**Ledger generation:** 2524 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.151 | 82.011 | 57.853 | +0.43% | +1.83% | 2.88x | 0.3 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.149518 | 74.470 | 56.016 | +1.59% | +0.69% | 5.62x | 7.2 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1668.37 | 74.390 | 57.028 | +0.29% | +0.47% | 6.58x | 0.1 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | WLFI/USD | 0.01444 | 72.903 | 59.346 | +10.40% | +1.63% | 1.54x | 41.6 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | SOL/USD | 72.72 | 68.355 | 56.533 | +0.32% | +0.74% | 1.81x | 1.4 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | VVV/USD | 24.499 | 66.292 | 55.092 | +0.51% | -0.16% | 2.20x | 6.9 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.05229 | 62.952 | 49.197 | +0.83% | -0.25% | 4.34x | 11.5 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0596673 | 60.877 | 59.460 | +0.65% | +0.67% | 0.81x | 0.1 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002855 | 53.537 | 53.231 | +1.86% | +0.78% | 0.64x | 10.5 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ASTER/USD | 0.48362 | 47.700 | 41.657 | +1.38% | +0.55% | 1.33x | 3.9 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.05218 | 45.310 | 38.580 | +0.77% | +0.31% | 1.52x | 3.8 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 12 | TIA/USD | 0.333 | 44.898 | 34.000 | +0.76% | +0.64% | 1.77x | 6.0 | 2026-12-01T02:12:39.096565+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 59.460 | 0.0596673 | +0.67% | 0.81x |
| 2 | WLFI/USD | 59.346 | 0.01444 | +1.63% | 1.54x |
| 3 | NEAR/USD | 57.853 | 3.151 | +1.83% | 2.88x |
| 4 | ETH/USD | 57.028 | 1668.37 | +0.47% | 6.58x |
| 5 | SOL/USD | 56.533 | 72.72 | +0.74% | 1.81x |
| 6 | ADA/USD | 56.016 | 0.149518 | +0.69% | 5.62x |
| 7 | VVV/USD | 55.092 | 24.499 | -0.16% | 2.20x |
| 8 | PUMP/USD | 53.231 | 0.002855 | +0.78% | 0.64x |
| 9 | NIGHT/USD | 49.197 | 0.05229 | -0.25% | 4.34x |
| 10 | ASTER/USD | 41.657 | 0.48362 | +0.55% | 1.33x |
| 11 | HBAR/USD | 38.580 | 0.05218 | +0.31% | 1.52x |
| 12 | TIA/USD | 34.000 | 0.333 | +0.64% | 1.77x |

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

- Persisted scans: 2524; predictions: 22484; observations: 1529587.
- Matured sampled outcomes across 1/6/24/48h: 59096; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46558919552 · **Generation:** 2524 · **Legacy run:** 46558919552
**Main quote time:** 2026-12-01T02:12:47.245198+00:00 · **Legacy report time:** 2026-12-01T02:13:55.314588+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.151 | 82.01 | +1.83% | 2.88x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.149518 | 74.47 | +0.69% | 5.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1668.37 | 74.39 | +0.47% | 6.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLFI/USD | 0.01444 | 72.90 | +1.63% | 1.54x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 5 | SOL/USD ⭐ | 72.72 | 68.36 | +0.74% | 1.81x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | VVV/USD | 24.499 | 66.29 | -0.16% | 2.20x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.05229 | 62.95 | -0.25% | 4.34x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 8 | XDG/USD | 0.0596673 | 60.88 | +0.67% | 0.81x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | PUMP/USD | 0.002855 | 53.54 | +0.78% | 0.64x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 10 | ASTER/USD ⭐ | 0.48362 | 47.70 | +0.55% | 1.33x | STRONG 79/100 | HIGH 60/100 | Watch |
| 11 | HBAR/USD ⭐ | 0.05218 | 45.31 | +0.31% | 1.52x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 12 | TIA/USD | 0.333 | 44.90 | +0.64% | 1.77x | MODERATE 67/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1429 | 91.07 | +2.00% | 1.21x | 12077 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1665.76 | 62.94 | +0.47% | 6.58x | 47867 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.149128 | 61.97 | +0.69% | 5.62x | 7540 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD | 0.7597 | 54.60 | +1.62% | 1.51x | 4527 | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | SOL/USD ⭐ | 72.6 | 53.78 | +0.74% | 1.81x | 30771 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 6 | ASTER/USD ⭐ | 0.48362 | 51.44 | +0.55% | 1.33x | 3278 | STRONG 81/100 | HIGH 60/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.05218 | 44.64 | +0.31% | 1.52x | 3899 | STRONG 77/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ADA/USD, ETH/USD, SOL/USD, ASTER/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
