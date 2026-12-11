# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T06:00:08.393486+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48724198925
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e5d855ad78313b375409a6d2963cb27d271b93a2 (atomic ledger/results publication)
**Ledger generation:** 3765 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 0.713 | 99.647 | 68.803 | +10.39% | +3.17% | 4.01x | 14.0 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10061 | 91.761 | 80.380 | +4.19% | -0.33% | 2.30x | 8.0 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.1223 | 85.206 | 80.880 | +4.27% | +0.67% | 1.10x | 2.5 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LTC/USD | 36.62 | 64.081 | 63.730 | +1.64% | -0.03% | 1.05x | 5.5 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CAP/USD | 0.102852 | 55.259 | 41.433 | +2.54% | -0.23% | 2.67x | 30.7 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XMR/USD | 349.24 | 49.670 | 53.485 | +1.68% | +0.72% | 0.26x | 19.8 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ADA/USD | 0.124917 | 44.120 | 41.760 | +0.51% | +0.04% | 1.22x | 4.2 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04144 | 43.975 | 51.025 | +0.51% | -0.07% | 0.33x | 2.4 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.7676 | 41.488 | 41.160 | +1.33% | -0.08% | 1.07x | 24.9 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5719 | 40.493 | 50.075 | +0.30% | -0.19% | 0.14x | 3.5 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0471075 | 40.007 | 44.550 | +0.45% | -0.07% | 0.58x | 1.1 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.023525 | 39.898 | 37.373 | +1.36% | -0.22% | 1.36x | 5.9 | 2026-12-11T05:59:59.265035+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 80.880 | 0.1223 | +0.67% | 1.10x |
| 2 | ALGO/USD | 80.380 | 0.10061 | -0.33% | 2.30x |
| 3 | RIVER/USD | 68.803 | 0.713 | +3.17% | 4.01x |
| 4 | LTC/USD | 63.730 | 36.62 | -0.03% | 1.05x |
| 5 | XMR/USD | 53.485 | 349.24 | +0.72% | 0.26x |
| 6 | NIGHT/USD | 51.025 | 0.04144 | -0.07% | 0.33x |
| 7 | SUI/USD | 50.075 | 0.5719 | -0.19% | 0.14x |
| 8 | XDG/USD | 44.550 | 0.0471075 | -0.07% | 0.58x |
| 9 | ADA/USD | 41.760 | 0.124917 | +0.04% | 1.22x |
| 10 | CAP/USD | 41.433 | 0.102852 | -0.23% | 2.67x |
| 11 | DGAI/USD | 41.160 | 0.7676 | -0.08% | 1.07x |
| 12 | SENT/USD | 37.373 | 0.023525 | -0.22% | 1.36x |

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

- Persisted scans: 3765; predictions: 35434; observations: 2279275.
- Matured sampled outcomes across 1/6/24/48h: 100811; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48724198925 · **Generation:** 3765 · **Legacy run:** 48724198925
**Main quote time:** 2026-12-11T06:00:08.393486+00:00 · **Legacy report time:** 2026-12-11T06:00:51.852853+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 0.713 | 99.65 | +3.17% | 4.01x | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10061 | 91.76 | -0.33% | 2.30x | STRONG 86/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD ⭐ | 0.1223 | 85.21 | +0.67% | 1.10x | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | LTC/USD ⭐ | 36.62 | 64.08 | -0.03% | 1.05x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | CAP/USD | 0.102852 | 55.26 | -0.23% | 2.67x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 6 | XMR/USD | 349.24 | 49.67 | +0.72% | 0.26x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | ADA/USD | 0.124917 | 44.12 | +0.04% | 1.22x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.04144 | 43.98 | -0.07% | 0.33x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DGAI/USD | 0.7676 | 41.49 | -0.08% | 1.07x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | SUI/USD | 0.5719 | 40.49 | -0.19% | 0.14x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0471075 | 40.01 | -0.07% | 0.58x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SENT/USD | 0.023525 | 39.90 | -0.22% | 1.36x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10058 | 91.14 | +0.54% | 2.13x | 15213 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.123248 | 85.98 | +0.20% | 1.05x | 8475 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | RIVER/USD ⭐ | 0.7109 | 77.97 | +4.56% | 3.87x | 1618 | STRONG 89/100 | EXTREME 99/100 | Do nothing |
| 4 | LTC/USD ⭐ | 36.59 | 60.54 | +0.16% | 1.08x | 14125 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** RIVER/USD, ALGO/USD, XLM/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
