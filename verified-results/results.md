# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T02:51:45.270832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51885765428
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5973e0c94d11aa62a6a73f29e49172b3d61021d8 (atomic ledger/results publication)
**Ledger generation:** 5434 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.0904 | 58.641 | 53.689 | +1.91% | +0.43% | 1.28x | 1.1 | 2026-12-26T02:51:40.847331+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CAP/USD | 0.106827 | 53.421 | 39.734 | +1.95% | +1.12% | 1.81x | 24.5 | 2026-12-26T02:51:40.847331+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TAO/USD | 175.9574 | 49.491 | 53.750 | +1.28% | -0.28% | 0.71x | 9.6 | 2026-12-26T02:51:40.847331+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | FIGHT/USD | 0.02291 | 35.498 | 37.709 | +3.29% | -0.04% | 0.80x | 35.0 | 2026-12-26T02:51:40.847331+00:00 | Not calibrated | WEAK 13/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | VVV/USD | 32.754 | 29.272 | 39.611 | +0.96% | -0.43% | 0.18x | 10.4 | 2026-12-26T02:51:40.847331+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 53.750 | 175.9574 | -0.28% | 0.71x |
| 2 | CC/USD | 53.689 | 0.0904 | +0.43% | 1.28x |
| 3 | CAP/USD | 39.734 | 0.106827 | +1.12% | 1.81x |
| 4 | VVV/USD | 39.611 | 32.754 | -0.43% | 0.18x |
| 5 | FIGHT/USD | 37.709 | 0.02291 | -0.04% | 0.80x |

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

- Persisted scans: 5434; predictions: 52850; observations: 3281512.
- Matured sampled outcomes across 1/6/24/48h: 158034; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51885765428 · **Generation:** 5434 · **Legacy run:** 51885765428
**Main quote time:** 2026-12-26T02:51:45.270832+00:00 · **Legacy report time:** 2026-12-26T02:52:10.745235+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0904 | 58.64 | +0.43% | 1.28x | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.106827 | 53.42 | +1.12% | 1.81x | STRONG 72/100 | HIGH 67/100 | Watch |
| 3 | TAO/USD | 175.9574 | 49.49 | -0.28% | 0.71x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | FIGHT/USD | 0.02291 | 35.50 | -0.04% | 0.80x | WEAK 13/100 | EXTREME 85/100 | Do nothing |
| 5 | VVV/USD | 32.754 | 29.27 | -0.43% | 0.18x | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0904 | 66.60 | +0.43% | 1.28x | 10550 | STRONG 78/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.106895 | 60.65 | +1.12% | 1.81x | 8022 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | TRX/USD | 0.286415 | 44.39 | +0.06% | 1.87x | 3748 | MODERATE 57/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
