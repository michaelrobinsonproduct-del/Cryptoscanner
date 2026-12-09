# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T15:59:00.316303+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48342255239
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b674646dbc79bee896b58193cc7c9c544fa7d725 (atomic ledger/results publication)
**Ledger generation:** 3561 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.60238 | 98.605 | 86.724 | +4.63% | -0.62% | 3.27x | 1.4 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.98 | 96.065 | 98.436 | +7.86% | +0.23% | 0.65x | 3.1 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1526.05 | 93.588 | 99.967 | +6.84% | -0.56% | 0.64x | 0.1 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XBT/USD | 50493.5 | 91.825 | 99.990 | +6.77% | -0.32% | 0.34x | 0.0 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 36.51 | 91.526 | 85.084 | +4.49% | +0.61% | 1.34x | 2.7 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 62.79 | 88.082 | 90.681 | +5.21% | +0.18% | 0.65x | 1.6 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.82473 | 86.939 | 86.912 | +4.59% | -0.06% | 1.03x | 0.5 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ADA/USD | 0.131778 | 75.046 | 76.239 | +3.34% | -0.17% | 0.97x | 4.2 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | VVV/USD | 24.308 | 72.147 | 75.621 | +5.70% | +0.59% | 0.36x | 8.6 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0502606 | 69.496 | 79.666 | +3.58% | -0.36% | 0.16x | 0.8 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5366 | 68.159 | 51.576 | +2.25% | +0.32% | 4.24x | 1.9 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6082 | 67.085 | 72.771 | +2.98% | -0.02% | 0.44x | 1.6 | 2026-12-09T15:58:51.742916+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50493.5 | -0.32% | 0.34x |
| 2 | ETH/USD | 99.967 | 1526.05 | -0.56% | 0.64x |
| 3 | HYPE/USD | 98.436 | 63.98 | +0.23% | 0.65x |
| 4 | SOL/USD | 90.681 | 62.79 | +0.18% | 0.65x |
| 5 | XRP/USD | 86.912 | 0.82473 | -0.06% | 1.03x |
| 6 | LINK/USD | 86.724 | 7.60238 | -0.62% | 3.27x |
| 7 | LTC/USD | 85.084 | 36.51 | +0.61% | 1.34x |
| 8 | XDG/USD | 79.666 | 0.0502606 | -0.36% | 0.16x |
| 9 | ADA/USD | 76.239 | 0.131778 | -0.17% | 0.97x |
| 10 | VVV/USD | 75.621 | 24.308 | +0.59% | 0.36x |
| 11 | SUI/USD | 72.771 | 0.6082 | -0.02% | 0.44x |
| 12 | DOT/USD | 51.576 | 0.5366 | +0.32% | 4.24x |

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

- Persisted scans: 3561; predictions: 33460; observations: 2158052.
- Matured sampled outcomes across 1/6/24/48h: 93979; gap abstentions: 36253. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48342255239 · **Generation:** 3561 · **Legacy run:** 48342255239
**Main quote time:** 2026-12-09T15:59:00.316303+00:00 · **Legacy report time:** 2026-12-09T15:59:26.739699+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.60238 | 98.61 | -0.62% | 3.27x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 63.98 | 96.06 | +0.23% | 0.65x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1526.05 | 93.59 | -0.56% | 0.64x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | XBT/USD | 50493.5 | 91.82 | -0.32% | 0.34x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD ⭐ | 36.51 | 91.53 | +0.61% | 1.34x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 62.79 | 88.08 | +0.18% | 0.65x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.82473 | 86.94 | -0.06% | 1.03x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 8 | ADA/USD | 0.131778 | 75.05 | -0.17% | 0.97x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | VVV/USD | 24.308 | 72.15 | +0.59% | 0.36x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0502606 | 69.50 | -0.36% | 0.16x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | DOT/USD | 0.5366 | 68.16 | +0.32% | 4.24x | STRONG 89/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.6082 | 67.08 | -0.02% | 0.44x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.51 | 97.70 | +0.61% | 1.34x | 13552 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD | 0.76616 | 78.44 | +0.18% | 1.11x | 40305 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
