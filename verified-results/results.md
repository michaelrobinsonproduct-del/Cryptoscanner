# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T07:12:43.285158+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52470330289
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 467c0566c8dc72a5fba768b6ab1f49cb9b64d480 (atomic ledger/results publication)
**Ledger generation:** 5770 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.798 | 74.527 | 71.922 | +2.95% | -1.19% | 1.85x | 7.4 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2242 | 60.677 | 58.686 | +0.82% | -0.48% | 1.44x | 4.1 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10868 | 59.809 | 53.085 | +1.94% | -0.37% | 1.86x | 11.0 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 4 | UNI/USD | 4.6813 | 59.724 | 46.448 | +0.96% | -0.34% | 4.27x | 4.5 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5612 | 56.147 | 57.810 | +0.94% | -0.16% | 0.91x | 1.8 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | HBAR/USD | 0.04609 | 44.385 | 48.530 | +1.43% | -0.28% | 0.73x | 4.3 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | LINK/USD | 7.66046 | 43.229 | 50.297 | +1.05% | +0.08% | 0.25x | 2.8 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.02988 | 42.998 | 51.970 | +3.25% | -0.17% | 0.19x | 3.3 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.124045 | 42.563 | 42.084 | +0.46% | -0.17% | 1.13x | 5.0 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286062 | 40.279 | 45.893 | +0.62% | -0.02% | 0.45x | 0.0 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.7208 | 33.099 | 34.701 | +0.37% | -0.01% | 0.84x | 22.5 | 2026-12-29T07:12:35.758943+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 71.922 | 37.798 | -1.19% | 1.85x |
| 2 | NEAR/USD | 58.686 | 2.2242 | -0.48% | 1.44x |
| 3 | SUI/USD | 57.810 | 0.5612 | -0.16% | 0.91x |
| 4 | ALGO/USD | 53.085 | 0.10868 | -0.37% | 1.86x |
| 5 | ZAMA/USD | 51.970 | 0.02988 | -0.17% | 0.19x |
| 6 | LINK/USD | 50.297 | 7.66046 | +0.08% | 0.25x |
| 7 | HBAR/USD | 48.530 | 0.04609 | -0.28% | 0.73x |
| 8 | UNI/USD | 46.448 | 4.6813 | -0.34% | 4.27x |
| 9 | TRX/USD | 45.893 | 0.286062 | -0.02% | 0.45x |
| 10 | ADA/USD | 42.084 | 0.124045 | -0.17% | 1.13x |
| 11 | DGAI/USD | 34.701 | 0.7208 | -0.01% | 0.84x |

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

- Persisted scans: 5770; predictions: 55348; observations: 3484470.
- Matured sampled outcomes across 1/6/24/48h: 168526; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52470330289 · **Generation:** 5770 · **Legacy run:** 52470330289
**Main quote time:** 2026-12-29T07:12:43.285158+00:00 · **Legacy report time:** 2026-12-29T07:13:15.328990+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.798 | 74.53 | -1.19% | 1.85x | MODERATE 57/100 | HIGH 65/100 | Watch |
| 2 | NEAR/USD | 2.2242 | 60.68 | -0.48% | 1.44x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.10868 | 59.81 | -0.37% | 1.86x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 4 | UNI/USD | 4.6813 | 59.72 | -0.34% | 4.27x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5612 | 56.15 | -0.16% | 0.91x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | HBAR/USD | 0.04609 | 44.39 | -0.28% | 0.73x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | LINK/USD | 7.66046 | 43.23 | +0.08% | 0.25x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZAMA/USD | 0.02988 | 43.00 | -0.17% | 0.19x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 9 | ADA/USD | 0.124045 | 42.56 | -0.17% | 1.13x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | TRX/USD | 0.286062 | 40.28 | -0.02% | 0.45x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DGAI/USD | 0.7208 | 33.10 | -0.01% | 0.84x | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing |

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
