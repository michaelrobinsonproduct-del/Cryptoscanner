# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T17:19:44.196146+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48359180734
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e2a53f9415fbde32c4a83608a7388d31577c77d4 (atomic ledger/results publication)
**Ledger generation:** 3569 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50809 | 101.578 | 98.947 | +7.43% | +0.57% | 0.98x | 2.1 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.49 | 98.402 | 98.424 | +7.03% | +0.66% | 0.67x | 3.2 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SOL/USD | 62.01 | 97.651 | 81.523 | +3.90% | +0.23% | 3.32x | 1.6 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TRUST/USD | 0.07469 | 93.867 | 74.840 | +6.17% | +3.53% | 1.14x | 29.5 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 5 | VVV/USD | 24.441 | 92.196 | 79.170 | +6.28% | +2.32% | 1.14x | 18.8 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 76/100 | HIGH 68/100 | Watch | WATCH |
| 6 | AAVE/USD | 91.75 | 89.347 | 71.500 | +3.66% | +0.57% | 19.48x | 4.4 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1507.36 | 87.194 | 92.245 | +5.53% | +0.17% | 0.41x | 2.9 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6004 | 76.961 | 63.768 | +1.66% | +0.12% | 2.26x | 3.3 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 36.15 | 74.237 | 75.837 | +3.46% | -0.25% | 0.96x | 5.5 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.049484 | 73.773 | 68.579 | +1.98% | +0.04% | 1.50x | 0.5 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.81146 | 72.640 | 75.127 | +2.91% | +0.19% | 0.65x | 0.5 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.48976 | 69.943 | 75.043 | +3.08% | +0.02% | 0.48x | 3.0 | 2026-12-09T17:19:34.915626+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 98.947 | 50809 | +0.57% | 0.98x |
| 2 | HYPE/USD | 98.424 | 63.49 | +0.66% | 0.67x |
| 3 | ETH/USD | 92.245 | 1507.36 | +0.17% | 0.41x |
| 4 | SOL/USD | 81.523 | 62.01 | +0.23% | 3.32x |
| 5 | VVV/USD | 79.170 | 24.441 | +2.32% | 1.14x |
| 6 | LTC/USD | 75.837 | 36.15 | -0.25% | 0.96x |
| 7 | XRP/USD | 75.127 | 0.81146 | +0.19% | 0.65x |
| 8 | LINK/USD | 75.043 | 7.48976 | +0.02% | 0.48x |
| 9 | TRUST/USD | 74.840 | 0.07469 | +3.53% | 1.14x |
| 10 | AAVE/USD | 71.500 | 91.75 | +0.57% | 19.48x |
| 11 | XDG/USD | 68.579 | 0.049484 | +0.04% | 1.50x |
| 12 | SUI/USD | 63.768 | 0.6004 | +0.12% | 2.26x |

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

- Persisted scans: 3569; predictions: 33556; observations: 2162828.
- Matured sampled outcomes across 1/6/24/48h: 94135; gap abstentions: 36349. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48359180734 · **Generation:** 3569 · **Legacy run:** 48359180734
**Main quote time:** 2026-12-09T17:19:44.196146+00:00 · **Legacy report time:** 2026-12-09T17:20:20.749692+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50809 | 101.58 | +0.57% | 0.98x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD | 63.49 | 98.40 | +0.66% | 0.67x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | SOL/USD | 62.01 | 97.65 | +0.23% | 3.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUST/USD ⭐ | 0.07469 | 93.87 | +3.53% | 1.14x | STRONG 82/100 | VERY_HIGH 84/100 | Watch |
| 5 | VVV/USD ⭐ | 24.441 | 92.20 | +2.32% | 1.14x | STRONG 86/100 | HIGH 68/100 | Watch |
| 6 | AAVE/USD | 91.75 | 89.35 | +0.57% | 19.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1507.36 | 87.19 | +0.17% | 0.41x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.6004 | 76.96 | +0.12% | 2.26x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 36.15 | 74.24 | -0.25% | 0.96x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.049484 | 73.77 | +0.04% | 1.50x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.81146 | 72.64 | +0.19% | 0.65x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.48976 | 69.94 | +0.02% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07469 | 90.75 | +2.09% | 2.16x | 17623 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.515 | 81.56 | +0.51% | 1.31x | 7490 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRUST/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
