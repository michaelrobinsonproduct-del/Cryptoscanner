# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T00:14:24.124886+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50557228659
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4f36b89807899420d8cd4bcf10a708676c4e66fa (atomic ledger/results publication)
**Ledger generation:** 4730 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.41 | 70.502 | 59.669 | +2.92% | +2.80% | 0.68x | 6.8 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002918 | 49.864 | 40.723 | +0.62% | +0.62% | 1.60x | 3.4 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MORPHO/USD | 1.72851 | 38.194 | 31.235 | +0.75% | +0.15% | 1.62x | 12.6 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 4 | AAVE/USD | 96.75 | 32.901 | 35.504 | +0.36% | +0.28% | 0.60x | 7.2 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1557 | 32.252 | 33.713 | +1.24% | +0.32% | 0.69x | 12.9 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.648 | 31.383 | 30.172 | +0.50% | +0.30% | 0.97x | 9.2 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5968 | 27.305 | 32.675 | +0.29% | +0.05% | 0.44x | 5.0 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 8 | W/USD | 0.006715 | 21.773 | 27.890 | +0.34% | -0.39% | 0.58x | 10.4 | 2026-12-20T00:14:16.060661+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 59.669 | 29.41 | +2.80% | 0.68x |
| 2 | PUMP/USD | 40.723 | 0.002918 | +0.62% | 1.60x |
| 3 | AAVE/USD | 35.504 | 96.75 | +0.28% | 0.60x |
| 4 | PONS/USD | 33.713 | 0.1557 | +0.32% | 0.69x |
| 5 | DOT/USD | 32.675 | 0.5968 | +0.05% | 0.44x |
| 6 | MORPHO/USD | 31.235 | 1.72851 | +0.15% | 1.62x |
| 7 | DCR/USD | 30.172 | 7.648 | +0.30% | 0.97x |
| 8 | W/USD | 27.890 | 0.006715 | -0.39% | 0.58x |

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

- Persisted scans: 4730; predictions: 46620; observations: 2858171.
- Matured sampled outcomes across 1/6/24/48h: 137362; gap abstentions: 45122. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50557228659 · **Generation:** 4730 · **Legacy run:** 50557228659
**Main quote time:** 2026-12-20T00:14:24.124886+00:00 · **Legacy report time:** 2026-12-20T00:15:06.031626+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.41 | 70.50 | +2.80% | 0.68x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002918 | 49.86 | +0.62% | 1.60x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 3 | MORPHO/USD ⭐ | 1.72851 | 38.19 | +0.15% | 1.62x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 4 | AAVE/USD | 96.75 | 32.90 | +0.28% | 0.60x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 5 | PONS/USD | 0.1557 | 32.25 | +0.32% | 0.69x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 6 | DCR/USD | 7.648 | 31.38 | +0.30% | 0.97x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 7 | DOT/USD | 0.5968 | 27.30 | +0.05% | 0.44x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 8 | W/USD | 0.006715 | 21.77 | -0.39% | 0.58x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.398 | 73.74 | +2.88% | 1.40x | 6175 | STRONG 87/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 178.7998 | 48.08 | +0.14% | 5.06x | 13975 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002918 | 47.44 | +0.62% | 1.78x | 4382 | STRONG 79/100 | HIGH 55/100 | Consider small entry |
| 4 | MORPHO/USD ⭐ | 1.73229 | 40.43 | +0.76% | 1.78x | 2850 | STRONG 70/100 | HIGH 66/100 | Watch |

**Same-run overlap:** VVV/USD, PUMP/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
