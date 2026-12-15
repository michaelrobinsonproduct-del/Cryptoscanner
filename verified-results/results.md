# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T16:48:54.857041+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49593180715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 380af44aab51071c9fd3d3b8300eba5b81cb03b3 (atomic ledger/results publication)
**Ledger generation:** 4269 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09808 | 85.052 | 94.899 | +7.78% | -0.65% | 0.34x | 10.2 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ADA/USD | 0.120575 | 70.232 | 61.088 | +2.44% | -0.23% | 2.03x | 6.1 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.07317 | 68.695 | 67.270 | +4.60% | +0.59% | 0.85x | 8.2 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.588 | 68.272 | 69.038 | +9.19% | +1.07% | 0.39x | 24.6 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03498 | 67.626 | 59.476 | +1.66% | +0.06% | 1.79x | 2.9 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CRV/USD | 0.12037 | 65.442 | 54.783 | +3.24% | -0.13% | 2.13x | 5.0 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 7 | INJ/USD | 4.726 | 64.451 | 53.431 | +2.23% | -0.51% | 2.36x | 6.4 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | QNT/USD | 114.29 | 63.298 | 64.002 | +2.79% | -0.15% | 1.00x | 6.1 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | VVV/USD | 22.342 | 61.862 | 71.338 | +3.82% | -1.18% | 0.64x | 7.6 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | UNI/USD | 3.8201 | 56.982 | 45.272 | +0.72% | -0.08% | 2.21x | 4.7 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 61.48 | 52.665 | 60.622 | +0.92% | -0.13% | 0.27x | 1.6 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SKY/USD | 0.04223 | 44.619 | 29.500 | +0.28% | +0.02% | 4.79x | 7.1 | 2026-12-15T16:48:48.064549+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.899 | 0.09808 | -0.65% | 0.34x |
| 2 | VVV/USD | 71.338 | 22.342 | -1.18% | 0.64x |
| 3 | PEARL/USD | 69.038 | 1.588 | +1.07% | 0.39x |
| 4 | CC/USD | 67.270 | 0.07317 | +0.59% | 0.85x |
| 5 | QNT/USD | 64.002 | 114.29 | -0.15% | 1.00x |
| 6 | ADA/USD | 61.088 | 0.120575 | -0.23% | 2.03x |
| 7 | HYPE/USD | 60.622 | 61.48 | -0.13% | 0.27x |
| 8 | NIGHT/USD | 59.476 | 0.03498 | +0.06% | 1.79x |
| 9 | CRV/USD | 54.783 | 0.12037 | -0.13% | 2.13x |
| 10 | INJ/USD | 53.431 | 4.726 | -0.51% | 2.36x |
| 11 | UNI/USD | 45.272 | 3.8201 | -0.08% | 2.21x |
| 12 | SKY/USD | 29.500 | 0.04223 | +0.02% | 4.79x |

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

- Persisted scans: 4269; predictions: 41140; observations: 2581807.
- Matured sampled outcomes across 1/6/24/48h: 121937; gap abstentions: 37907. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49593180715 · **Generation:** 4269 · **Legacy run:** 49593180715
**Main quote time:** 2026-12-15T16:48:54.857041+00:00 · **Legacy report time:** 2026-12-15T16:49:21.043191+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09808 | 85.05 | -0.65% | 0.34x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 2 | ADA/USD | 0.120575 | 70.23 | -0.23% | 2.03x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.07317 | 68.69 | +0.59% | 0.85x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | PEARL/USD | 1.588 | 68.27 | +1.07% | 0.39x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 5 | NIGHT/USD ⭐ | 0.03498 | 67.63 | +0.06% | 1.79x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | CRV/USD | 0.12037 | 65.44 | -0.13% | 2.13x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 7 | INJ/USD | 4.726 | 64.45 | -0.51% | 2.36x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | QNT/USD | 114.29 | 63.30 | -0.15% | 1.00x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | VVV/USD | 22.342 | 61.86 | -1.18% | 0.64x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 10 | UNI/USD | 3.8201 | 56.98 | -0.08% | 2.21x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 61.48 | 52.67 | -0.13% | 0.27x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SKY/USD | 0.04223 | 44.62 | +0.02% | 4.79x | MODERATE 67/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.0854 | 75.37 | +0.29% | 1.38x | 3256 | STRONG 78/100 | HIGH 66/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03498 | 66.06 | +0.06% | 1.79x | 23552 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
