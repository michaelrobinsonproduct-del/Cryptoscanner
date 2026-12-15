# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T06:57:18.178631+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49483252081
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eff9f1aca884149c347a76245e8268e577195735 (atomic ledger/results publication)
**Ledger generation:** 4219 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00772 | 73.913 | 71.820 | +6.19% | -1.27% | 1.84x | 25.9 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | ALGO/USD | 0.09208 | 64.840 | 50.436 | +1.19% | -0.12% | 2.52x | 5.4 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.04105 | 60.525 | 60.172 | +6.85% | -0.29% | 1.18x | 34.1 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | QNT/USD | 113.8 | 48.802 | 56.747 | +2.35% | -0.34% | 0.38x | 6.2 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ENA/USD | 0.0998 | 40.682 | 35.592 | +0.30% | -0.30% | 1.66x | 20.1 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3676.7 | 36.706 | 38.590 | +0.81% | +0.00% | 0.81x | 0.3 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 7 | INJ/USD | 4.681 | 36.079 | 45.358 | +1.25% | -0.89% | 0.52x | 8.6 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRUST/USD | 0.0818 | 16.576 | 26.262 | +0.59% | -0.23% | 0.15x | 20.8 | 2026-12-15T06:57:14.435162+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 71.820 | 0.00772 | -1.27% | 1.84x |
| 2 | SAPIEN/USD | 60.172 | 0.04105 | -0.29% | 1.18x |
| 3 | QNT/USD | 56.747 | 113.8 | -0.34% | 0.38x |
| 4 | ALGO/USD | 50.436 | 0.09208 | -0.12% | 2.52x |
| 5 | INJ/USD | 45.358 | 4.681 | -0.89% | 0.52x |
| 6 | XAUT/USD | 38.590 | 3676.7 | +0.00% | 0.81x |
| 7 | ENA/USD | 35.592 | 0.0998 | -0.30% | 1.66x |
| 8 | TRUST/USD | 26.262 | 0.0818 | -0.23% | 0.15x |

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

- Persisted scans: 4219; predictions: 40549; observations: 2552184.
- Matured sampled outcomes across 1/6/24/48h: 121063; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49483252081 · **Generation:** 4219 · **Legacy run:** 49483252081
**Main quote time:** 2026-12-15T06:57:18.178631+00:00 · **Legacy report time:** 2026-12-15T06:57:37.507125+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00772 | 73.91 | -1.27% | 1.84x | MODERATE 47/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | ALGO/USD | 0.09208 | 64.84 | -0.12% | 2.52x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 3 | SAPIEN/USD | 0.04105 | 60.52 | -0.29% | 1.18x | WEAK 30/100 | EXTREME 85/100 | Do nothing |
| 4 | QNT/USD | 113.8 | 48.80 | -0.34% | 0.38x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ENA/USD | 0.0998 | 40.68 | -0.30% | 1.66x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | XAUT/USD | 3676.7 | 36.71 | +0.00% | 0.81x | WEAK 38/100 | HIGH 67/100 | Watch |
| 7 | INJ/USD | 4.681 | 36.08 | -0.89% | 0.52x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRUST/USD | 0.0818 | 16.58 | -0.23% | 0.15x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.0701 | 46.64 | +0.19% | 5.57x | 5284 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
