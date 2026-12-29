# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T10:09:03.649934+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52497172126
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76860b3d51995fd54c6b03df4b6cae2eda171be1 (atomic ledger/results publication)
**Ledger generation:** 5787 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09536 | 109.687 | 85.609 | +7.75% | +1.82% | 8.85x | 8.4 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 38.413 | 83.559 | 82.278 | +4.62% | +0.43% | 0.91x | 10.2 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2274 | 69.893 | 60.154 | +0.96% | -0.02% | 1.98x | 3.1 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.558 | 69.176 | 54.624 | +0.36% | -0.09% | 47.83x | 1.8 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3164 | 60.832 | 70.801 | +7.51% | -0.22% | 0.11x | 12.7 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | LTC/USD | 39.92 | 59.150 | 55.505 | +0.25% | +0.00% | 1.36x | 2.5 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEREBRO/USD | 0.02268 | 55.832 | 58.127 | +8.57% | -1.05% | 1.29x | 35.4 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | WEAK 23/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | HBAR/USD | 0.04573 | 55.742 | 41.506 | +0.64% | -0.15% | 6.01x | 4.4 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00040198 | 55.396 | 61.464 | +8.12% | -0.27% | 0.53x | 31.2 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | INJ/USD | 5.011 | 50.184 | 34.584 | +0.26% | +0.12% | 7.77x | 4.0 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | KMNO/USD | 0.01905 | 47.919 | 57.778 | +8.42% | -1.05% | 0.54x | 37.1 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | ALGO/USD | 0.10887 | 46.482 | 56.075 | +2.12% | -0.45% | 0.26x | 7.4 | 2026-12-29T10:08:54.705763+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 85.609 | 0.09536 | +1.82% | 8.85x |
| 2 | VVV/USD | 82.278 | 38.413 | +0.43% | 0.91x |
| 3 | GRASS/USD | 70.801 | 0.3164 | -0.22% | 0.11x |
| 4 | AKE/USD | 61.464 | 0.00040198 | -0.27% | 0.53x |
| 5 | NEAR/USD | 60.154 | 2.2274 | -0.02% | 1.98x |
| 6 | ZEREBRO/USD | 58.127 | 0.02268 | -1.05% | 1.29x |
| 7 | KMNO/USD | 57.778 | 0.01905 | -1.05% | 0.54x |
| 8 | ALGO/USD | 56.075 | 0.10887 | -0.45% | 0.26x |
| 9 | LTC/USD | 55.505 | 39.92 | +0.00% | 1.36x |
| 10 | SUI/USD | 54.624 | 0.558 | -0.09% | 47.83x |
| 11 | HBAR/USD | 41.506 | 0.04573 | -0.15% | 6.01x |
| 12 | INJ/USD | 34.584 | 5.011 | +0.12% | 7.77x |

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

- Persisted scans: 5787; predictions: 55536; observations: 3494755.
- Matured sampled outcomes across 1/6/24/48h: 169064; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52497172126 · **Generation:** 5787 · **Legacy run:** 52497172126
**Main quote time:** 2026-12-29T10:09:03.649934+00:00 · **Legacy report time:** 2026-12-29T10:09:35.291100+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09536 | 109.69 | +1.82% | 8.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 38.413 | 83.56 | +0.43% | 0.91x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 3 | NEAR/USD | 2.2274 | 69.89 | -0.02% | 1.98x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.558 | 69.18 | -0.09% | 47.83x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | GRASS/USD | 0.3164 | 60.83 | -0.22% | 0.11x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 6 | LTC/USD | 39.92 | 59.15 | +0.00% | 1.36x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 7 | ZEREBRO/USD | 0.02268 | 55.83 | -1.05% | 1.29x | WEAK 23/100 | EXTREME 89/100 | Do nothing |
| 8 | HBAR/USD | 0.04573 | 55.74 | -0.15% | 6.01x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | AKE/USD | 0.00040198 | 55.40 | -0.27% | 0.53x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | INJ/USD | 5.011 | 50.18 | +0.12% | 7.77x | STRONG 70/100 | HIGH 60/100 | Watch |
| 11 | KMNO/USD | 0.01905 | 47.92 | -1.05% | 0.54x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 12 | ALGO/USD | 0.10887 | 46.48 | -0.45% | 0.26x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09554 | 98.97 | +1.82% | 8.85x | 11749 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
