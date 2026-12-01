# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T00:32:46.177139+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46545633528
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2a95117fbc9c634852f02b4755a937e58e8a9387 (atomic ledger/results publication)
**Ledger generation:** 2514 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1358 | 64.210 | 51.035 | +2.18% | -0.36% | 3.59x | 29.5 | 2026-12-01T00:32:41.733942+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | SPACE/USD | 0.005988 | 45.986 | 28.971 | +0.28% | +0.40% | 2.81x | 10.0 | 2026-12-01T00:32:41.733942+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0521 | 44.181 | 52.114 | +0.46% | -0.08% | 0.25x | 1.9 | 2026-12-01T00:32:41.733942+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SYRUP/USD | 0.07028 | 42.119 | 26.620 | +0.34% | +0.10% | 5.79x | 14.2 | 2026-12-01T00:32:41.733942+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ASTER/USD | 0.47837 | 35.298 | 32.830 | +0.28% | -0.12% | 1.31x | 5.8 | 2026-12-01T00:32:41.733942+00:00 | Not calibrated | WEAK 38/100 | HIGH 66/100 | Watch | WATCH |
| 6 | AKE/USD | 0.000895 | 10.755 | 21.114 | +0.52% | -0.82% | 0.37x | 31.4 | 2026-12-01T00:32:41.733942+00:00 | Not calibrated | WEAK 0/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 52.114 | 0.0521 | -0.08% | 0.25x |
| 2 | XTEN/USD | 51.035 | 0.1358 | -0.36% | 3.59x |
| 3 | ASTER/USD | 32.830 | 0.47837 | -0.12% | 1.31x |
| 4 | SPACE/USD | 28.971 | 0.005988 | +0.40% | 2.81x |
| 5 | SYRUP/USD | 26.620 | 0.07028 | +0.10% | 5.79x |
| 6 | AKE/USD | 21.114 | 0.000895 | -0.82% | 0.37x |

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

- Persisted scans: 2514; predictions: 22427; observations: 1523487.
- Matured sampled outcomes across 1/6/24/48h: 58778; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46545633528 · **Generation:** 2514 · **Legacy run:** 46545633528
**Main quote time:** 2026-12-01T00:32:46.177139+00:00 · **Legacy report time:** 2026-12-01T00:33:50.013473+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1358 | 64.21 | -0.36% | 3.59x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 2 | SPACE/USD ⭐ | 0.005988 | 45.99 | +0.40% | 2.81x | STRONG 83/100 | HIGH 66/100 | Consider small entry |
| 3 | NIGHT/USD | 0.0521 | 44.18 | -0.08% | 0.25x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SYRUP/USD ⭐ | 0.07028 | 42.12 | +0.10% | 5.79x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 5 | ASTER/USD | 0.47837 | 35.30 | -0.12% | 1.31x | WEAK 38/100 | HIGH 66/100 | Watch |
| 6 | AKE/USD | 0.000895 | 10.75 | -0.82% | 0.37x | WEAK 0/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.00599 | 35.46 | +0.40% | 2.81x | 4335 | STRONG 83/100 | HIGH 60/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.07019 | 30.74 | +0.10% | 5.79x | 2289 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SPACE/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
