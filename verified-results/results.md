# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T13:08:14.582769+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49546628285
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 360325c4ece11407b787efd85ef2ad95771621c6 (atomic ledger/results publication)
**Ledger generation:** 4247 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.04251 | 94.541 | 75.614 | +10.65% | +0.79% | 6.13x | 2.3 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ICNT/USD | 0.4646 | 89.830 | 71.033 | +6.51% | +0.89% | 2.43x | 21.6 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | QNT/USD | 116.18 | 86.615 | 75.842 | +4.49% | -0.59% | 2.37x | 4.3 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09946 | 83.323 | 91.666 | +9.30% | -0.08% | 0.21x | 14.1 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | INJ/USD | 4.83 | 83.286 | 68.596 | +4.48% | -0.06% | 2.96x | 10.4 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.38 | 80.048 | 70.172 | +2.40% | +0.14% | 1.92x | 3.2 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 149.0799 | 76.794 | 75.338 | +3.29% | -0.08% | 1.18x | 5.4 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 8 | MON/USD | 0.00777 | 70.420 | 73.162 | +6.88% | +0.00% | 0.73x | 25.7 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03589 | 68.725 | 75.401 | +4.30% | -0.66% | 0.66x | 8.4 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1036 | 66.960 | 67.256 | +4.12% | -0.76% | 1.35x | 9.7 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ADA/USD | 0.1218 | 64.166 | 68.665 | +3.48% | -0.17% | 0.63x | 5.8 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1400.5 | 63.257 | 63.535 | +1.22% | +0.02% | 0.96x | 0.1 | 2026-12-15T13:08:08.006213+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.666 | 0.09946 | -0.08% | 0.21x |
| 2 | QNT/USD | 75.842 | 116.18 | -0.59% | 2.37x |
| 3 | SAPIEN/USD | 75.614 | 0.04251 | +0.79% | 6.13x |
| 4 | NIGHT/USD | 75.401 | 0.03589 | -0.66% | 0.66x |
| 5 | TAO/USD | 75.338 | 149.0799 | -0.08% | 1.18x |
| 6 | MON/USD | 73.162 | 0.00777 | +0.00% | 0.73x |
| 7 | ICNT/USD | 71.033 | 0.4646 | +0.89% | 2.43x |
| 8 | HYPE/USD | 70.172 | 62.38 | +0.14% | 1.92x |
| 9 | ADA/USD | 68.665 | 0.1218 | -0.17% | 0.63x |
| 10 | INJ/USD | 68.596 | 4.83 | -0.06% | 2.96x |
| 11 | ENA/USD | 67.256 | 0.1036 | -0.76% | 1.35x |
| 12 | ETH/USD | 63.535 | 1400.5 | +0.02% | 0.96x |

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

- Persisted scans: 4247; predictions: 40876; observations: 2568780.
- Matured sampled outcomes across 1/6/24/48h: 121649; gap abstentions: 37327. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49546628285 · **Generation:** 4247 · **Legacy run:** 49546628285
**Main quote time:** 2026-12-15T13:08:14.582769+00:00 · **Legacy report time:** 2026-12-15T13:08:37.787406+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.04251 | 94.54 | +0.79% | 6.13x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.4646 | 89.83 | +0.89% | 2.43x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | QNT/USD | 116.18 | 86.62 | -0.59% | 2.37x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.09946 | 83.32 | -0.08% | 0.21x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 5 | INJ/USD | 4.83 | 83.29 | -0.06% | 2.96x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 6 | HYPE/USD ⭐ | 62.38 | 80.05 | +0.14% | 1.92x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 149.0799 | 76.79 | -0.08% | 1.18x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 8 | MON/USD | 0.00777 | 70.42 | +0.00% | 0.73x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 9 | NIGHT/USD | 0.03589 | 68.73 | -0.66% | 0.66x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | ENA/USD | 0.1036 | 66.96 | -0.76% | 1.35x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 11 | ADA/USD | 0.1218 | 64.17 | -0.17% | 0.63x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1400.5 | 63.26 | +0.02% | 0.96x | MODERATE 52/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.5225 | 88.16 | +0.31% | 5.01x | 6960 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.4638 | 82.49 | +0.89% | 2.43x | 6436 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 62.3 | 80.07 | +0.14% | 1.92x | 17343 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ICNT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
