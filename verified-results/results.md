# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T12:59:17.295289+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46264689403
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6ca0bc7b0e3266a84623fc5e1c834d4f78d1b8c3 (atomic ledger/results publication)
**Ledger generation:** 2303 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.98 | 69.923 | 56.313 | +0.41% | +0.10% | 2.31x | 3.2 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05314 | 56.077 | 60.439 | +0.91% | -0.28% | 0.70x | 1.9 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | LINK/USD | 9.15507 | 52.929 | 51.441 | +1.27% | -0.22% | 1.26x | 4.3 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 36/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.06598 | 46.988 | 30.158 | +0.84% | +0.37% | 3.06x | 13.7 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ASTER/USD | 0.49229 | 39.805 | 32.032 | +0.38% | -0.30% | 1.93x | 5.1 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.398e-06 | 39.700 | 44.721 | +0.65% | +0.06% | 0.47x | 8.8 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SENT/USD | 0.025458 | 36.615 | 34.443 | +0.98% | -0.44% | 1.44x | 7.1 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | EVAA/USD | 2.7354 | 35.801 | 28.895 | +1.31% | -1.62% | 3.45x | 34.1 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 9 | TIA/USD | 0.3281 | 26.052 | 32.932 | +0.68% | +0.24% | 0.19x | 6.1 | 2026-11-29T12:59:08.047629+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 60.439 | 0.05314 | -0.28% | 0.70x |
| 2 | HYPE/USD | 56.313 | 62.98 | +0.10% | 2.31x |
| 3 | LINK/USD | 51.441 | 9.15507 | -0.22% | 1.26x |
| 4 | PEPE/USD | 44.721 | 3.398e-06 | +0.06% | 0.47x |
| 5 | SENT/USD | 34.443 | 0.025458 | -0.44% | 1.44x |
| 6 | TIA/USD | 32.932 | 0.3281 | +0.24% | 0.19x |
| 7 | ASTER/USD | 32.032 | 0.49229 | -0.30% | 1.93x |
| 8 | SYRUP/USD | 30.158 | 0.06598 | +0.37% | 3.06x |
| 9 | EVAA/USD | 28.895 | 2.7354 | -1.62% | 3.45x |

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

- Persisted scans: 2303; predictions: 20055; observations: 1394941.
- Matured sampled outcomes across 1/6/24/48h: 50850; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46264689403 · **Generation:** 2303 · **Legacy run:** 46264689403
**Main quote time:** 2026-11-29T12:59:17.295289+00:00 · **Legacy report time:** 2026-11-29T13:00:13.840183+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.98 | 69.92 | +0.10% | 2.31x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.05314 | 56.08 | -0.28% | 0.70x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | LINK/USD | 9.15507 | 52.93 | -0.22% | 1.26x | WEAK 36/100 | HIGH 61/100 | Watch |
| 4 | SYRUP/USD | 0.06598 | 46.99 | +0.37% | 3.06x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 5 | ASTER/USD | 0.49229 | 39.80 | -0.30% | 1.93x | WEAK 40/100 | HIGH 66/100 | Watch |
| 6 | PEPE/USD | 3.398e-06 | 39.70 | +0.06% | 0.47x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 7 | SENT/USD | 0.025458 | 36.61 | -0.44% | 1.44x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 8 | EVAA/USD | 2.7354 | 35.80 | -1.62% | 3.45x | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing |
| 9 | TIA/USD | 0.3281 | 26.05 | +0.24% | 0.19x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 70.59 | 55.21 | +0.23% | 1.87x | 33983 | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.89 | 49.80 | +0.18% | 1.09x | 13715 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
