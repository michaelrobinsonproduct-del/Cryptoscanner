# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T14:14:36.426504+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46435841140
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 01ac6e886cab7ed67bc224657e367d222b01b2d6 (atomic ledger/results publication)
**Ledger generation:** 2454 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04961 | 86.666 | 70.356 | +5.89% | +0.26% | 4.42x | 10.1 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0576729 | 67.683 | 54.831 | +0.41% | -0.43% | 3.73x | 0.8 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | 2Z/USD | 0.01668 | 61.675 | 63.812 | +6.38% | +0.42% | 0.58x | 24.0 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | USELESS/USD | 0.07772 | 59.861 | 66.086 | +7.56% | -0.15% | 0.45x | 28.4 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | SYRUP/USD | 0.07292 | 58.267 | 65.934 | +6.13% | -1.15% | 0.81x | 16.7 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | WEAK 29/100 | EXTREME 90/100 | Do nothing | WATCH |
| 6 | XCN/USD | 0.00298 | 52.477 | 30.674 | +1.36% | +1.36% | 4.44x | 33.7 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DRV/USD | 0.37908 | 51.465 | 42.868 | +2.14% | -1.28% | 6.18x | 15.3 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ATOM/USD | 1.1783 | 48.977 | 33.934 | +1.44% | +0.01% | 2.97x | 15.3 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | RE/USD | 0.22194 | 44.747 | 60.402 | +11.84% | -2.60% | 0.73x | 36.1 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | WEAK 12/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.618e-06 | 44.190 | 34.669 | +0.81% | -1.10% | 12.41x | 8.3 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AAVE/USD | 91.85 | 43.212 | 34.841 | +0.26% | -0.52% | 2.10x | 5.4 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 12 | FUN/USD | 0.01149 | 33.855 | 36.433 | +1.77% | -0.26% | 0.87x | 17.4 | 2026-11-30T14:14:27.771007+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 70.356 | 0.04961 | +0.26% | 4.42x |
| 2 | USELESS/USD | 66.086 | 0.07772 | -0.15% | 0.45x |
| 3 | SYRUP/USD | 65.934 | 0.07292 | -1.15% | 0.81x |
| 4 | 2Z/USD | 63.812 | 0.01668 | +0.42% | 0.58x |
| 5 | RE/USD | 60.402 | 0.22194 | -2.60% | 0.73x |
| 6 | XDG/USD | 54.831 | 0.0576729 | -0.43% | 3.73x |
| 7 | DRV/USD | 42.868 | 0.37908 | -1.28% | 6.18x |
| 8 | FUN/USD | 36.433 | 0.01149 | -0.26% | 0.87x |
| 9 | AAVE/USD | 34.841 | 91.85 | -0.52% | 2.10x |
| 10 | SHIB/USD | 34.669 | 3.618e-06 | -1.10% | 12.41x |
| 11 | ATOM/USD | 33.934 | 1.1783 | +0.01% | 2.97x |
| 12 | XCN/USD | 30.674 | 0.00298 | +1.36% | 4.44x |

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

- Persisted scans: 2454; predictions: 21791; observations: 1486892.
- Matured sampled outcomes across 1/6/24/48h: 56316; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46435841140 · **Generation:** 2454 · **Legacy run:** 46435841140
**Main quote time:** 2026-11-30T14:14:36.426504+00:00 · **Legacy report time:** 2026-11-30T14:15:29.645711+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.04961 | 86.67 | +0.26% | 4.42x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 2 | XDG/USD | 0.0576729 | 67.68 | -0.43% | 3.73x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | 2Z/USD | 0.01668 | 61.68 | +0.42% | 0.58x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 4 | USELESS/USD | 0.07772 | 59.86 | -0.15% | 0.45x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 5 | SYRUP/USD | 0.07292 | 58.27 | -1.15% | 0.81x | WEAK 29/100 | EXTREME 90/100 | Do nothing |
| 6 | XCN/USD ⭐ | 0.00298 | 52.48 | +1.36% | 4.44x | STRONG 81/100 | HIGH 67/100 | Consider small entry |
| 7 | DRV/USD | 0.37908 | 51.46 | -1.28% | 6.18x | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ATOM/USD | 1.1783 | 48.98 | +0.01% | 2.97x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 9 | RE/USD | 0.22194 | 44.75 | -2.60% | 0.73x | WEAK 12/100 | EXTREME 97/100 | Do nothing |
| 10 | SHIB/USD | 3.618e-06 | 44.19 | -1.10% | 12.41x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | AAVE/USD | 91.85 | 43.21 | -0.52% | 2.10x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 12 | FUN/USD | 0.01149 | 33.85 | -0.26% | 0.87x | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XCN/USD ⭐ | 0.00298 | 53.14 | +0.68% | 4.54x | 6569 | STRONG 82/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** XCN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
