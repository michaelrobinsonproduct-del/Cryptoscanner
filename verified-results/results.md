# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T07:01:51.052809+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50593554986
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4ae9f65bc2786b9a5bcf69c500c4157475d735d5 (atomic ledger/results publication)
**Ledger generation:** 4758 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.596 | 79.434 | 68.917 | +3.57% | -0.39% | 2.25x | 8.1 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.0478 | 72.941 | 79.163 | +7.46% | -2.14% | 1.45x | 14.7 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | RIVER/USD | 1.3106 | 70.083 | 67.180 | +9.44% | -1.61% | 2.10x | 21.5 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | PONS/USD | 0.1583 | 36.644 | 45.497 | +2.93% | -1.00% | 0.61x | 12.6 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.1158 | 26.434 | 35.327 | +2.15% | -0.11% | 0.17x | 29.4 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | WEAK 8/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | PROS/USD | 0.6046 | 22.352 | 29.180 | +0.70% | +0.22% | 0.21x | 14.9 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | EIGEN/USD | 0.0865 | 21.863 | 30.803 | +2.37% | -1.71% | 0.96x | 34.8 | 2026-12-20T07:01:46.837320+00:00 | Not calibrated | WEAK 6/100 | EXTREME 96/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 79.163 | 0.0478 | -2.14% | 1.45x |
| 2 | VVV/USD | 68.917 | 29.596 | -0.39% | 2.25x |
| 3 | RIVER/USD | 67.180 | 1.3106 | -1.61% | 2.10x |
| 4 | PONS/USD | 45.497 | 0.1583 | -1.00% | 0.61x |
| 5 | USELESS/USD | 35.327 | 0.1158 | -0.11% | 0.17x |
| 6 | EIGEN/USD | 30.803 | 0.0865 | -1.71% | 0.96x |
| 7 | PROS/USD | 29.180 | 0.6046 | +0.22% | 0.21x |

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

- Persisted scans: 4758; predictions: 46790; observations: 2875027.
- Matured sampled outcomes across 1/6/24/48h: 138240; gap abstentions: 45443. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50593554986 · **Generation:** 4758 · **Legacy run:** 50593554986
**Main quote time:** 2026-12-20T07:01:51.052809+00:00 · **Legacy report time:** 2026-12-20T07:02:24.861450+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.596 | 79.43 | -0.39% | 2.25x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.0478 | 72.94 | -2.14% | 1.45x | MODERATE 51/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | RIVER/USD | 1.3106 | 70.08 | -1.61% | 2.10x | MODERATE 55/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | PONS/USD | 0.1583 | 36.64 | -1.00% | 0.61x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 5 | USELESS/USD | 0.1158 | 26.43 | -0.11% | 0.17x | WEAK 8/100 | EXTREME 93/100 | Do nothing |
| 6 | PROS/USD | 0.6046 | 22.35 | +0.22% | 0.21x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 7 | EIGEN/USD | 0.0865 | 21.86 | -1.71% | 0.96x | WEAK 6/100 | EXTREME 96/100 | Do nothing |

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
