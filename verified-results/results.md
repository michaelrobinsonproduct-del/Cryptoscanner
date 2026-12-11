# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T15:15:09.060254+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48810312800
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4af7117f829ccde37fbcae2a972f02edfc607030 (atomic ledger/results publication)
**Ledger generation:** 3805 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10068 | 102.029 | 77.904 | +4.27% | +1.82% | 6.88x | 13.9 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 37.27 | 84.778 | 77.749 | +3.44% | +1.06% | 1.17x | 2.7 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1154 | 75.283 | 72.456 | +9.28% | +1.05% | 0.76x | 8.7 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.325 | 73.734 | 76.311 | +6.94% | +1.15% | 0.17x | 18.6 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.119138 | 73.240 | 57.117 | +1.57% | +0.22% | 10.67x | 2.8 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SENT/USD | 0.024883 | 70.863 | 72.282 | +7.21% | -0.88% | 1.30x | 7.2 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5449 | 67.222 | 48.339 | +2.21% | +0.78% | 3.22x | 1.8 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.6091 | 56.376 | 55.504 | +5.19% | +0.23% | 0.97x | 28.5 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0952 | 55.396 | 53.110 | +2.48% | +1.06% | 0.70x | 10.5 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | FHE/USD | 0.01925 | 54.237 | 60.344 | +7.42% | -0.88% | 0.83x | 31.2 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3672.1 | 52.274 | 37.124 | +0.41% | +0.03% | 2.74x | 0.3 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ATOM/USD | 1.0151 | 51.635 | 41.204 | +2.18% | +0.51% | 1.79x | 9.9 | 2026-12-11T15:15:00.626370+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 77.904 | 0.10068 | +1.82% | 6.88x |
| 2 | LTC/USD | 77.749 | 37.27 | +1.06% | 1.17x |
| 3 | GRASS/USD | 76.311 | 0.325 | +1.15% | 0.17x |
| 4 | PONS/USD | 72.456 | 0.1154 | +1.05% | 0.76x |
| 5 | SENT/USD | 72.282 | 0.024883 | -0.88% | 1.30x |
| 6 | FHE/USD | 60.344 | 0.01925 | -0.88% | 0.83x |
| 7 | XLM/USD | 57.117 | 0.119138 | +0.22% | 10.67x |
| 8 | PIEVERSE/USD | 55.504 | 4.6091 | +0.23% | 0.97x |
| 9 | ENA/USD | 53.110 | 0.0952 | +1.06% | 0.70x |
| 10 | DOT/USD | 48.339 | 0.5449 | +0.78% | 3.22x |
| 11 | ATOM/USD | 41.204 | 1.0151 | +0.51% | 1.79x |
| 12 | XAUT/USD | 37.124 | 3672.1 | +0.03% | 2.74x |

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

- Persisted scans: 3805; predictions: 35911; observations: 2303141.
- Matured sampled outcomes across 1/6/24/48h: 102787; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48810312800 · **Generation:** 3805 · **Legacy run:** 48810312800
**Main quote time:** 2026-12-11T15:15:09.060254+00:00 · **Legacy report time:** 2026-12-11T15:15:47.314659+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10068 | 102.03 | +1.82% | 6.88x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 37.27 | 84.78 | +1.06% | 1.17x | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | PONS/USD | 0.1154 | 75.28 | +1.05% | 0.76x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 4 | GRASS/USD | 0.325 | 73.73 | +1.15% | 0.17x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD ⭐ | 0.119138 | 73.24 | +0.22% | 10.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SENT/USD | 0.024883 | 70.86 | -0.88% | 1.30x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 7 | DOT/USD ⭐ | 0.5449 | 67.22 | +0.78% | 3.22x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 8 | PIEVERSE/USD | 4.6091 | 56.38 | +0.23% | 0.97x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 9 | ENA/USD | 0.0952 | 55.40 | +1.06% | 0.70x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 10 | FHE/USD | 0.01925 | 54.24 | -0.88% | 0.83x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 11 | XAUT/USD | 3672.1 | 52.27 | +0.03% | 2.74x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | ATOM/USD | 1.0151 | 51.64 | +0.51% | 1.79x | STRONG 71/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1008 | 100.00 | +2.69% | 6.36x | 16678 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 37.26 | 81.84 | +1.06% | 1.17x | 15493 | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | DOT/USD ⭐ | 0.5448 | 72.25 | +0.78% | 3.22x | 12083 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.118712 | 70.48 | +0.22% | 10.67x | 8513 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | FUN/USD | 0.01029 | 58.37 | +0.59% | 1.38x | 2237 | STRONG 74/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, LTC/USD, XLM/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
