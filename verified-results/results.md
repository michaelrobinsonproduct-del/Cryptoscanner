# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T21:03:34.879980+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52612592348
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98a74f42d1109b71be6f25bd2d5883a619cbaa25 (atomic ledger/results publication)
**Ledger generation:** 5851 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 852.7 | 103.664 | 84.622 | +4.37% | +0.81% | 4.42x | 1.9 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11259 | 102.806 | 91.601 | +5.61% | -0.20% | 2.22x | 5.3 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2612 | 87.025 | 69.354 | +2.49% | +0.53% | 3.33x | 6.2 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.05807 | 76.247 | 85.195 | +6.55% | -1.09% | 0.65x | 12.1 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.441 | 70.735 | 77.185 | +6.11% | +0.32% | 0.20x | 4.9 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BASED/USD | 0.06223 | 68.202 | 70.549 | +11.66% | -2.17% | 1.85x | 12.8 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | GENIUS/USD | 0.2099 | 64.893 | 66.545 | +10.88% | +0.81% | 0.43x | 19.1 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.2865 | 57.235 | 42.004 | +0.78% | +0.05% | 2.97x | 0.9 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | WIF/USD | 0.1138 | 50.423 | 50.286 | +4.02% | -0.70% | 1.36x | 17.6 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | CAP/USD | 0.103624 | 49.799 | 58.572 | +3.84% | -0.26% | 0.26x | 2.5 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | ZAMA/USD | 0.02991 | 42.903 | 51.333 | +3.35% | +0.03% | 0.14x | 6.7 | 2026-12-29T21:03:27.997287+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.601 | 0.11259 | -0.20% | 2.22x |
| 2 | STRK/USD | 85.195 | 0.05807 | -1.09% | 0.65x |
| 3 | ZEC/USD | 84.622 | 852.7 | +0.81% | 4.42x |
| 4 | PEARL/USD | 77.185 | 1.441 | +0.32% | 0.20x |
| 5 | BASED/USD | 70.549 | 0.06223 | -2.17% | 1.85x |
| 6 | NEAR/USD | 69.354 | 2.2612 | +0.53% | 3.33x |
| 7 | GENIUS/USD | 66.545 | 0.2099 | +0.81% | 0.43x |
| 8 | CAP/USD | 58.572 | 0.103624 | -0.26% | 0.26x |
| 9 | ZAMA/USD | 51.333 | 0.02991 | +0.03% | 0.14x |
| 10 | WIF/USD | 50.286 | 0.1138 | -0.70% | 1.36x |
| 11 | TRX/USD | 42.004 | 0.2865 | +0.05% | 2.97x |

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

- Persisted scans: 5851; predictions: 56277; observations: 3533456.
- Matured sampled outcomes across 1/6/24/48h: 171380; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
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

**Writer:** 52612592348 · **Generation:** 5851 · **Legacy run:** 52612592348
**Main quote time:** 2026-12-29T21:03:34.879980+00:00 · **Legacy report time:** 2026-12-29T21:04:11.068252+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 852.7 | 103.66 | +0.81% | 4.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.11259 | 102.81 | -0.20% | 2.22x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2612 | 87.02 | +0.53% | 3.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.05807 | 76.25 | -1.09% | 0.65x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 5 | PEARL/USD | 1.441 | 70.73 | +0.32% | 0.20x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | BASED/USD | 0.06223 | 68.20 | -2.17% | 1.85x | MODERATE 49/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | GENIUS/USD | 0.2099 | 64.89 | +0.81% | 0.43x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 8 | TRX/USD | 0.2865 | 57.23 | +0.05% | 2.97x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | WIF/USD | 0.1138 | 50.42 | -0.70% | 1.36x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 10 | CAP/USD | 0.103624 | 49.80 | -0.26% | 0.26x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | ZAMA/USD | 0.02991 | 42.90 | +0.03% | 0.14x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 852.81 | 96.37 | +0.81% | 4.42x | 44983 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2602 | 80.36 | +0.53% | 3.33x | 14735 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
