# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T23:11:19.742952+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52185416209
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7500052cb26ead10f739f4d24386ba08b5e03fb6 (atomic ledger/results publication)
**Ledger generation:** 5615 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.00339 | 76.806 | 78.806 | +8.34% | +0.00% | 0.80x | 8.8 | 2026-12-27T23:11:15.443591+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.3392 | 70.902 | 72.246 | +10.68% | -0.56% | 1.14x | 10.5 | 2026-12-27T23:11:15.443591+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03962 | 65.216 | 67.224 | +3.34% | +0.10% | 0.75x | 2.5 | 2026-12-27T23:11:15.443591+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 398.88 | 61.431 | 66.431 | +2.51% | -0.08% | 0.54x | 12.3 | 2026-12-27T23:11:15.443591+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.70984 | 54.162 | 55.586 | +3.01% | -0.60% | 1.16x | 16.8 | 2026-12-27T23:11:15.443591+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | EUL/USD | 0.707 | 25.784 | 34.091 | +1.36% | +0.14% | 0.10x | 14.2 | 2026-12-27T23:11:15.443591+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 78.806 | 0.00339 | +0.00% | 0.80x |
| 2 | RIVER/USD | 72.246 | 1.3392 | -0.56% | 1.14x |
| 3 | NIGHT/USD | 67.224 | 0.03962 | +0.10% | 0.75x |
| 4 | XMR/USD | 66.431 | 398.88 | -0.08% | 0.54x |
| 5 | DGAI/USD | 55.586 | 0.70984 | -0.60% | 1.16x |
| 6 | EUL/USD | 34.091 | 0.707 | +0.14% | 0.10x |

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

- Persisted scans: 5615; predictions: 54231; observations: 3390755.
- Matured sampled outcomes across 1/6/24/48h: 164640; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52185416209 · **Generation:** 5615 · **Legacy run:** 52185416209
**Main quote time:** 2026-12-27T23:11:19.742952+00:00 · **Legacy report time:** 2026-12-27T23:11:49.458496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.00339 | 76.81 | +0.00% | 0.80x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 2 | RIVER/USD | 1.3392 | 70.90 | -0.56% | 1.14x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 3 | NIGHT/USD | 0.03962 | 65.22 | +0.10% | 0.75x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 398.88 | 61.43 | -0.08% | 0.54x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | DGAI/USD | 0.70984 | 54.16 | -0.60% | 1.16x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | EUL/USD | 0.707 | 25.78 | +0.14% | 0.10x | WEAK 28/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
