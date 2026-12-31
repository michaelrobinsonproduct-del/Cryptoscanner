# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T16:31:40.597045+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52999078889
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ca670d7a68f63d729b61ccfdbff9d3d573139c57 (atomic ledger/results publication)
**Ledger generation:** 6067 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.5 | 90.231 | 88.070 | +5.03% | -0.42% | 1.42x | 4.3 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 1005.5 | 82.797 | 72.575 | +3.30% | -0.96% | 4.55x | 11.0 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PAXG/USD | 3549.74 | 66.039 | 50.935 | +1.22% | +0.02% | 3.27x | 0.1 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.09759 | 62.384 | 55.846 | +0.27% | +1.62% | 0.85x | 2.0 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOMI/USD | 0.192 | 56.425 | 57.905 | +9.97% | +0.37% | 0.67x | 36.5 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | WEAK 43/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | STRK/USD | 0.07417 | 55.200 | 49.035 | +0.79% | -1.07% | 2.15x | 23.0 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 7 | POPCAT/USD | 0.02614 | 54.931 | 46.165 | +3.57% | -1.25% | 6.41x | 23.0 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.003545 | 54.604 | 59.066 | +1.81% | -1.12% | 1.11x | 8.5 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | GRASS/USD | 0.3411 | 48.817 | 52.839 | +3.36% | -0.44% | 0.82x | 11.7 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | ACU/USD | 0.109 | 44.951 | 51.198 | +3.71% | -1.63% | 1.19x | 18.4 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | ATOM/USD | 0.9489 | 41.876 | 52.129 | +3.61% | -0.85% | 0.40x | 11.6 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | GEN/USD | 0.02616 | 33.421 | 38.538 | +3.07% | -0.65% | 0.81x | 34.6 | 2026-12-31T16:31:34.548478+00:00 | Not calibrated | WEAK 12/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 88.070 | 69.5 | -0.42% | 1.42x |
| 2 | ZEC/USD | 72.575 | 1005.5 | -0.96% | 4.55x |
| 3 | PUMP/USD | 59.066 | 0.003545 | -1.12% | 1.11x |
| 4 | SOMI/USD | 57.905 | 0.192 | +0.37% | 0.67x |
| 5 | CC/USD | 55.846 | 0.09759 | +1.62% | 0.85x |
| 6 | GRASS/USD | 52.839 | 0.3411 | -0.44% | 0.82x |
| 7 | ATOM/USD | 52.129 | 0.9489 | -0.85% | 0.40x |
| 8 | ACU/USD | 51.198 | 0.109 | -1.63% | 1.19x |
| 9 | PAXG/USD | 50.935 | 3549.74 | +0.02% | 3.27x |
| 10 | STRK/USD | 49.035 | 0.07417 | -1.07% | 2.15x |
| 11 | POPCAT/USD | 46.165 | 0.02614 | -1.25% | 6.41x |
| 12 | GEN/USD | 38.538 | 0.02616 | -0.65% | 0.81x |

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

- Persisted scans: 6067; predictions: 58824; observations: 3664078.
- Matured sampled outcomes across 1/6/24/48h: 181255; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1277 (sampled only; not a success-rate estimate).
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

**Writer:** 52999078889 · **Generation:** 6067 · **Legacy run:** 52999078889
**Main quote time:** 2026-12-31T16:31:40.597045+00:00 · **Legacy report time:** 2026-12-31T16:32:30.593362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.5 | 90.23 | -0.42% | 1.42x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 1005.5 | 82.80 | -0.96% | 4.55x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 3 | PAXG/USD | 3549.74 | 66.04 | +0.02% | 3.27x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | CC/USD | 0.09759 | 62.38 | +1.62% | 0.85x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | SOMI/USD | 0.192 | 56.42 | +0.37% | 0.67x | WEAK 43/100 | EXTREME 94/100 | Do nothing |
| 6 | STRK/USD | 0.07417 | 55.20 | -1.07% | 2.15x | MODERATE 48/100 | VERY_HIGH 77/100 | Watch |
| 7 | POPCAT/USD | 0.02614 | 54.93 | -1.25% | 6.41x | MODERATE 47/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | PUMP/USD | 0.003545 | 54.60 | -1.12% | 1.11x | WEAK 37/100 | VERY_HIGH 72/100 | Watch |
| 9 | GRASS/USD | 0.3411 | 48.82 | -0.44% | 0.82x | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | ACU/USD | 0.109 | 44.95 | -1.63% | 1.19x | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | ATOM/USD | 0.9489 | 41.88 | -0.85% | 0.40x | WEAK 21/100 | EXTREME 87/100 | Do nothing |
| 12 | GEN/USD | 0.02616 | 33.42 | -0.65% | 0.81x | WEAK 12/100 | EXTREME 85/100 | Do nothing |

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
