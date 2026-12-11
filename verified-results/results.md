# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T10:11:28.923004+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48760152893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c1cab74718350c353be7583d0ce1f14e1d09fdd (atomic ledger/results publication)
**Ledger generation:** 3782 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0474415 | 74.338 | 57.766 | +1.16% | +0.31% | 61.86x | 1.6 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AKE/USD | 0.00056938 | 70.574 | 58.290 | +6.92% | +1.15% | 1.65x | 36.8 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1136 | 69.181 | 68.002 | +7.58% | +1.15% | 0.54x | 17.6 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025162 | 67.273 | 71.132 | +8.41% | -1.85% | 1.54x | 9.9 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | SUI/USD | 0.5739 | 65.807 | 58.654 | +0.65% | +0.16% | 1.64x | 1.7 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.12043 | 64.544 | 69.429 | +2.67% | +0.54% | 0.24x | 5.0 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 36.54 | 63.231 | 62.172 | +1.42% | +0.47% | 0.87x | 5.5 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1456.58 | 61.657 | 58.997 | +0.58% | +0.38% | 1.07x | 0.1 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | GBP/USD | 1.29681 | 59.472 | 58.158 | +0.50% | +0.12% | 1.07x | 0.6 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BILL/USD | 0.003833 | 54.355 | 54.761 | +4.16% | +1.05% | 0.43x | 10.5 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | BNB/USD | 443.44 | 49.062 | 42.524 | +0.70% | +0.23% | 1.54x | 1.8 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 12 | RENDER/USD | 1.078 | 43.054 | 29.827 | +0.28% | +0.19% | 2.23x | 9.3 | 2026-12-11T10:11:20.277029+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 71.132 | 0.025162 | -1.85% | 1.54x |
| 2 | XLM/USD | 69.429 | 0.12043 | +0.54% | 0.24x |
| 3 | PONS/USD | 68.002 | 0.1136 | +1.15% | 0.54x |
| 4 | LTC/USD | 62.172 | 36.54 | +0.47% | 0.87x |
| 5 | ETH/USD | 58.997 | 1456.58 | +0.38% | 1.07x |
| 6 | SUI/USD | 58.654 | 0.5739 | +0.16% | 1.64x |
| 7 | AKE/USD | 58.290 | 0.00056938 | +1.15% | 1.65x |
| 8 | GBP/USD | 58.158 | 1.29681 | +0.12% | 1.07x |
| 9 | XDG/USD | 57.766 | 0.0474415 | +0.31% | 61.86x |
| 10 | BILL/USD | 54.761 | 0.003833 | +1.05% | 0.43x |
| 11 | BNB/USD | 42.524 | 443.44 | +0.23% | 1.54x |
| 12 | RENDER/USD | 29.827 | 1.078 | +0.19% | 2.23x |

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

- Persisted scans: 3782; predictions: 35635; observations: 2289415.
- Matured sampled outcomes across 1/6/24/48h: 101694; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 696 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48760152893 · **Generation:** 3782 · **Legacy run:** 48760152893
**Main quote time:** 2026-12-11T10:11:28.923004+00:00 · **Legacy report time:** 2026-12-11T10:12:06.640685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0474415 | 74.34 | +0.31% | 61.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD ⭐ | 0.00056938 | 70.57 | +1.15% | 1.65x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | PONS/USD | 0.1136 | 69.18 | +1.15% | 0.54x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | SENT/USD | 0.025162 | 67.27 | -1.85% | 1.54x | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | SUI/USD | 0.5739 | 65.81 | +0.16% | 1.64x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.12043 | 64.54 | +0.54% | 0.24x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 36.54 | 63.23 | +0.47% | 0.87x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD ⭐ | 1456.58 | 61.66 | +0.38% | 1.07x | STRONG 76/100 | HIGH 62/100 | Watch |
| 9 | GBP/USD ⭐ | 1.29681 | 59.47 | +0.12% | 1.07x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | BILL/USD | 0.003833 | 54.36 | +1.05% | 0.43x | MODERATE 52/100 | EXTREME 88/100 | Do nothing |
| 11 | BNB/USD | 443.44 | 49.06 | +0.23% | 1.54x | STRONG 70/100 | HIGH 55/100 | Watch |
| 12 | RENDER/USD | 1.078 | 43.05 | +0.19% | 2.23x | MODERATE 67/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00056938 | 77.08 | +1.15% | 1.65x | 3892 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0474698 | 69.53 | +0.31% | 61.86x | 6311 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1457.79 | 61.22 | +0.38% | 1.07x | 41503 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | GBP/USD ⭐ | 1.29672 | 57.27 | +0.12% | 1.07x | 26513 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, AKE/USD, ETH/USD, GBP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
