# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T02:59:55.761341+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48701784968
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4b8f654d9a0e7b424c8426efc92d9bda2f3c7cca (atomic ledger/results publication)
**Ledger generation:** 3750 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 349.79 | 70.278 | 62.683 | +1.84% | -0.37% | 1.94x | 2.6 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09728 | 66.159 | 55.589 | +0.75% | -0.89% | 5.17x | 9.3 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FET/USD | 0.088 | 57.320 | 42.889 | +1.97% | -0.11% | 6.07x | 22.8 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04369 | 50.160 | 60.457 | +3.68% | -1.18% | 0.56x | 13.8 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | WEAK 25/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | AVAX/USD | 5.604 | 46.109 | 40.263 | +0.38% | -0.36% | 1.76x | 3.6 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.047117 | 41.102 | 45.874 | +0.47% | -0.27% | 0.66x | 0.6 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ZRO/USD | 0.657 | 40.176 | 22.374 | +0.46% | +0.62% | 2.47x | 30.4 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5725 | 39.822 | 49.691 | +0.40% | -0.31% | 0.17x | 3.5 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDC/USD | 0.02388 | 35.264 | 27.721 | +0.55% | +0.00% | 1.75x | 16.7 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.76043 | 27.765 | 27.939 | +0.38% | -0.01% | 0.99x | 37.6 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | WEAK 4/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1065 | 21.679 | 28.194 | +0.85% | -1.20% | 0.95x | 18.8 | 2026-12-11T02:59:49.450011+00:00 | Not calibrated | WEAK 11/100 | EXTREME 90/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 62.683 | 349.79 | -0.37% | 1.94x |
| 2 | STRK/USD | 60.457 | 0.04369 | -1.18% | 0.56x |
| 3 | ALGO/USD | 55.589 | 0.09728 | -0.89% | 5.17x |
| 4 | SUI/USD | 49.691 | 0.5725 | -0.31% | 0.17x |
| 5 | XDG/USD | 45.874 | 0.047117 | -0.27% | 0.66x |
| 6 | FET/USD | 42.889 | 0.088 | -0.11% | 6.07x |
| 7 | AVAX/USD | 40.263 | 5.604 | -0.36% | 1.76x |
| 8 | PONS/USD | 28.194 | 0.1065 | -1.20% | 0.95x |
| 9 | DGAI/USD | 27.939 | 0.76043 | -0.01% | 0.99x |
| 10 | XDC/USD | 27.721 | 0.02388 | +0.00% | 1.75x |
| 11 | ZRO/USD | 22.374 | 0.657 | +0.62% | 2.47x |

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

- Persisted scans: 3750; predictions: 35260; observations: 2270359.
- Matured sampled outcomes across 1/6/24/48h: 100236; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 664 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48701784968 · **Generation:** 3750 · **Legacy run:** 48701784968
**Main quote time:** 2026-12-11T02:59:55.761341+00:00 · **Legacy report time:** 2026-12-11T03:00:38.515678+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 349.79 | 70.28 | -0.37% | 1.94x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.09728 | 66.16 | -0.89% | 5.17x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | FET/USD | 0.088 | 57.32 | -0.11% | 6.07x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 4 | STRK/USD | 0.04369 | 50.16 | -1.18% | 0.56x | WEAK 25/100 | EXTREME 86/100 | Do nothing |
| 5 | AVAX/USD | 5.604 | 46.11 | -0.36% | 1.76x | WEAK 43/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.047117 | 41.10 | -0.27% | 0.66x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ZRO/USD ⭐ | 0.657 | 40.18 | +0.62% | 2.47x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 8 | SUI/USD | 0.5725 | 39.82 | -0.31% | 0.17x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDC/USD ⭐ | 0.02388 | 35.26 | +0.00% | 1.75x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 10 | DGAI/USD | 0.76043 | 27.77 | -0.01% | 0.99x | WEAK 4/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | PONS/USD | 0.1065 | 21.68 | -1.20% | 0.95x | WEAK 11/100 | EXTREME 90/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02387 | 38.30 | +0.29% | 5.66x | 3018 | STRONG 79/100 | HIGH 66/100 | Consider small entry |
| 2 | ZRO/USD ⭐ | 0.657 | 31.65 | +1.23% | 3.15x | 1420 | STRONG 76/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ZRO/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
