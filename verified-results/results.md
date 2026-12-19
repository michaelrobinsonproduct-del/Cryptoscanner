# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T15:48:12.202073+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50506116991
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 29ef92075a5b75b27c93c66c845f20f7d709a08e (atomic ledger/results publication)
**Ledger generation:** 4694 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.261 | 104.318 | 84.273 | +11.25% | +1.01% | 2.69x | 3.8 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1283 | 104.313 | 82.130 | +6.65% | +1.44% | 4.58x | 15.6 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 181.1504 | 95.638 | 96.386 | +10.31% | +0.69% | 0.58x | 7.2 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0502688 | 94.724 | 82.834 | +4.97% | +0.04% | 2.17x | 0.0 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 4.139e-06 | 91.296 | 84.019 | +4.55% | -0.14% | 1.80x | 2.4 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47343.1 | 90.714 | 80.156 | +3.60% | -0.02% | 2.06x | 0.0 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 376.82 | 88.246 | 89.341 | +5.27% | +0.76% | 0.51x | 5.0 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03828 | 85.843 | 91.587 | +6.69% | -0.13% | 0.49x | 2.6 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.7971 | 80.184 | 79.401 | +3.51% | -0.19% | 1.17x | 0.4 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 60.3 | 77.400 | 85.840 | +4.52% | -0.23% | 0.27x | 1.7 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1563.06 | 72.612 | 77.365 | +3.20% | -0.11% | 0.58x | 0.1 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LINK/USD | 7.97601 | 69.046 | 66.097 | +1.80% | +0.00% | 1.29x | 3.0 | 2026-12-19T15:48:06.049123+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.386 | 181.1504 | +0.69% | 0.58x |
| 2 | NIGHT/USD | 91.587 | 0.03828 | -0.13% | 0.49x |
| 3 | XMR/USD | 89.341 | 376.82 | +0.76% | 0.51x |
| 4 | SOL/USD | 85.840 | 60.3 | -0.23% | 0.27x |
| 5 | WLD/USD | 84.273 | 0.261 | +1.01% | 2.69x |
| 6 | PEPE/USD | 84.019 | 4.139e-06 | -0.14% | 1.80x |
| 7 | XDG/USD | 82.834 | 0.0502688 | +0.04% | 2.17x |
| 8 | ENA/USD | 82.130 | 0.1283 | +1.44% | 4.58x |
| 9 | XBT/USD | 80.156 | 47343.1 | -0.02% | 2.06x |
| 10 | XRP/USD | 79.401 | 0.7971 | -0.19% | 1.17x |
| 11 | ETH/USD | 77.365 | 1563.06 | -0.11% | 0.58x |
| 12 | LINK/USD | 66.097 | 7.97601 | +0.00% | 1.29x |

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

- Persisted scans: 4694; predictions: 46192; observations: 2836507.
- Matured sampled outcomes across 1/6/24/48h: 136366; gap abstentions: 44486. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50506116991 · **Generation:** 4694 · **Legacy run:** 50506116991
**Main quote time:** 2026-12-19T15:48:12.202073+00:00 · **Legacy report time:** 2026-12-19T15:48:48.217221+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.261 | 104.32 | +1.01% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1283 | 104.31 | +1.44% | 4.58x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | TAO/USD | 181.1504 | 95.64 | +0.69% | 0.58x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDG/USD | 0.0502688 | 94.72 | +0.04% | 2.17x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 4.139e-06 | 91.30 | -0.14% | 1.80x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47343.1 | 90.71 | -0.02% | 2.06x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 376.82 | 88.25 | +0.76% | 0.51x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03828 | 85.84 | -0.13% | 0.49x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.7971 | 80.18 | -0.19% | 1.17x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 60.3 | 77.40 | -0.23% | 0.27x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1563.06 | 72.61 | -0.11% | 0.58x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | LINK/USD | 7.97601 | 69.05 | +0.00% | 1.29x | MODERATE 60/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1281 | 91.26 | +1.44% | 4.58x | 5163 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2613 | 86.52 | +1.01% | 2.69x | 10822 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | INJ/USD | 5.07 | 81.24 | +0.46% | 1.18x | 4256 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** WLD/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
