# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T21:24:00.046527+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51172637787
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9e7dc38a8771c72e5025ae571ed3f460af34912c (atomic ledger/results publication)
**Ledger generation:** 5069 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10542 | 103.498 | 95.244 | +9.37% | +0.11% | 1.77x | 9.5 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 43.41 | 98.265 | 80.944 | +4.20% | +1.05% | 2.21x | 4.6 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47545.7 | 95.527 | 94.184 | +5.66% | +0.17% | 1.05x | 0.9 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0508473 | 94.050 | 99.990 | +6.61% | +0.29% | 0.26x | 0.0 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 68.74 | 93.619 | 91.161 | +5.48% | +0.43% | 1.03x | 4.4 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SOL/USD | 60.36 | 86.239 | 82.203 | +4.12% | +0.27% | 1.27x | 3.3 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77663 | 85.807 | 74.367 | +3.05% | +0.45% | 1.92x | 4.0 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | STRK/USD | 0.05417 | 84.275 | 73.836 | +11.25% | +1.25% | 1.42x | 25.9 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 9 | VVV/USD | 30.468 | 73.712 | 75.325 | +4.67% | -0.51% | 1.09x | 24.3 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | ETH/USD | 1531.39 | 72.953 | 75.220 | +3.07% | +0.02% | 0.76x | 2.5 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.15534 | 69.184 | 84.860 | +5.19% | -1.61% | 0.24x | 12.9 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5719 | 66.252 | 69.148 | +2.27% | +0.09% | 0.67x | 3.5 | 2026-12-22T21:23:53.177413+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.990 | 0.0508473 | +0.29% | 0.26x |
| 2 | ALGO/USD | 95.244 | 0.10542 | +0.11% | 1.77x |
| 3 | XBT/USD | 94.184 | 47545.7 | +0.17% | 1.05x |
| 4 | HYPE/USD | 91.161 | 68.74 | +0.43% | 1.03x |
| 5 | ONDO/USD | 84.860 | 0.15534 | -1.61% | 0.24x |
| 6 | SOL/USD | 82.203 | 60.36 | +0.27% | 1.27x |
| 7 | LTC/USD | 80.944 | 43.41 | +1.05% | 2.21x |
| 8 | VVV/USD | 75.325 | 30.468 | -0.51% | 1.09x |
| 9 | ETH/USD | 75.220 | 1531.39 | +0.02% | 0.76x |
| 10 | XRP/USD | 74.367 | 0.77663 | +0.45% | 1.92x |
| 11 | STRK/USD | 73.836 | 0.05417 | +1.25% | 1.42x |
| 12 | SUI/USD | 69.148 | 0.5719 | +0.09% | 0.67x |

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

- Persisted scans: 5069; predictions: 49453; observations: 3061814.
- Matured sampled outcomes across 1/6/24/48h: 144460; gap abstentions: 49260. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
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

**Writer:** 51172637787 · **Generation:** 5069 · **Legacy run:** 51172637787
**Main quote time:** 2026-12-22T21:24:00.046527+00:00 · **Legacy report time:** 2026-12-22T21:24:47.685762+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10542 | 103.50 | +0.11% | 1.77x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 43.41 | 98.27 | +1.05% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47545.7 | 95.53 | +0.17% | 1.05x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0508473 | 94.05 | +0.29% | 0.26x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD ⭐ | 68.74 | 93.62 | +0.43% | 1.03x | STRONG 92/100 | HIGH 62/100 | Watch |
| 6 | SOL/USD ⭐ | 60.36 | 86.24 | +0.27% | 1.27x | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.77663 | 85.81 | +0.45% | 1.92x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | STRK/USD ⭐ | 0.05417 | 84.28 | +1.25% | 1.42x | STRONG 87/100 | HIGH 67/100 | Watch |
| 9 | VVV/USD | 30.468 | 73.71 | -0.51% | 1.09x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 10 | ETH/USD | 1531.39 | 72.95 | +0.02% | 0.76x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | ONDO/USD | 0.15534 | 69.18 | -1.61% | 0.24x | WEAK 35/100 | EXTREME 86/100 | Do nothing |
| 12 | SUI/USD | 0.5719 | 66.25 | +0.09% | 0.67x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.34 | 98.57 | +0.27% | 1.27x | 35505 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 47576.2 | 97.35 | +0.17% | 1.05x | 165782 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD ⭐ | 43.48 | 93.51 | +1.05% | 2.21x | 12859 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 68.66 | 92.66 | +0.43% | 1.03x | 11193 | STRONG 91/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD ⭐ | 0.77621 | 90.66 | +0.45% | 1.92x | 32034 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ALGO/USD ⭐ | 0.10517 | 88.42 | +0.11% | 1.77x | 14633 | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | OP/USD | 0.06281 | 87.61 | +1.41% | 5.62x | 1790 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 8 | STRK/USD ⭐ | 0.05412 | 82.50 | +1.25% | 1.42x | 6275 | STRONG 91/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD, LTC/USD, XBT/USD, HYPE/USD, SOL/USD, XRP/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
