# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T06:27:40.261707+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49478987526
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f68e62692780b37499ab2fd8a819465f74a75147 (atomic ledger/results publication)
**Ledger generation:** 4216 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00769 | 69.464 | 69.107 | +5.78% | +0.00% | 1.04x | 26.0 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09285 | 68.058 | 55.680 | +2.03% | -0.52% | 5.21x | 5.4 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FHE/USD | 0.02015 | 64.564 | 58.900 | +10.90% | +0.85% | 1.14x | 35.0 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | QNT/USD | 114.9 | 63.208 | 61.210 | +3.34% | +0.23% | 1.09x | 13.1 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CAP/USD | 0.129023 | 53.725 | 37.953 | +0.46% | +0.15% | 2.70x | 6.0 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | INJ/USD | 4.741 | 48.236 | 54.537 | +2.55% | -1.19% | 0.97x | 8.4 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5426 | 46.046 | 31.507 | +0.26% | -0.09% | 5.35x | 9.2 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SAPIEN/USD | 0.03982 | 39.582 | 50.104 | +3.64% | -2.02% | 0.96x | 15.1 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3675.2 | 29.625 | 38.305 | +0.77% | +0.01% | 0.13x | 0.3 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | SENT/USD | 0.022552 | 19.599 | 13.862 | +0.28% | -0.87% | 2.01x | 37.9 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | TRUST/USD | 0.08257 | 18.754 | 33.551 | +1.54% | -1.60% | 0.32x | 19.5 | 2026-12-15T06:27:35.493651+00:00 | Not calibrated | WEAK 9/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.107 | 0.00769 | +0.00% | 1.04x |
| 2 | QNT/USD | 61.210 | 114.9 | +0.23% | 1.09x |
| 3 | FHE/USD | 58.900 | 0.02015 | +0.85% | 1.14x |
| 4 | ALGO/USD | 55.680 | 0.09285 | -0.52% | 5.21x |
| 5 | INJ/USD | 54.537 | 4.741 | -1.19% | 0.97x |
| 6 | SAPIEN/USD | 50.104 | 0.03982 | -2.02% | 0.96x |
| 7 | XAUT/USD | 38.305 | 3675.2 | +0.01% | 0.13x |
| 8 | CAP/USD | 37.953 | 0.129023 | +0.15% | 2.70x |
| 9 | TRUST/USD | 33.551 | 0.08257 | -1.60% | 0.32x |
| 10 | DOT/USD | 31.507 | 0.5426 | -0.09% | 5.35x |
| 11 | SENT/USD | 13.862 | 0.022552 | -0.87% | 2.01x |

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

- Persisted scans: 4216; predictions: 40522; observations: 2550378.
- Matured sampled outcomes across 1/6/24/48h: 120960; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49478987526 · **Generation:** 4216 · **Legacy run:** 49478987526
**Main quote time:** 2026-12-15T06:27:40.261707+00:00 · **Legacy report time:** 2026-12-15T06:28:03.980566+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00769 | 69.46 | +0.00% | 1.04x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 2 | ALGO/USD | 0.09285 | 68.06 | -0.52% | 5.21x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | FHE/USD ⭐ | 0.02015 | 64.56 | +0.85% | 1.14x | MODERATE 62/100 | EXTREME 86/100 | Do nothing |
| 4 | QNT/USD ⭐ | 114.9 | 63.21 | +0.23% | 1.09x | STRONG 72/100 | HIGH 68/100 | Watch |
| 5 | CAP/USD ⭐ | 0.129023 | 53.73 | +0.15% | 2.70x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD | 4.741 | 48.24 | -1.19% | 0.97x | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | DOT/USD | 0.5426 | 46.05 | -0.09% | 5.35x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 8 | SAPIEN/USD | 0.03982 | 39.58 | -2.02% | 0.96x | WEAK 20/100 | VERY_HIGH 83/100 | Do nothing |
| 9 | XAUT/USD | 3675.2 | 29.62 | +0.01% | 0.13x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 10 | SENT/USD | 0.022552 | 19.60 | -0.87% | 2.01x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 11 | TRUST/USD | 0.08257 | 18.75 | -1.60% | 0.32x | WEAK 9/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 114.9 | 71.70 | +0.23% | 1.09x | 6364 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | FHE/USD ⭐ | 0.02015 | 61.59 | +0.85% | 1.14x | 1155 | MODERATE 61/100 | EXTREME 96/100 | Do nothing |
| 3 | CAP/USD ⭐ | 0.128958 | 41.75 | +0.15% | 2.70x | 9861 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** FHE/USD, QNT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
