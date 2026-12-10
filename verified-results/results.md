# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T19:00:25.950851+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48621797504
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99597f4b52a0e7993d3fa80b76b99e8b5b7d7f74 (atomic ledger/results publication)
**Ledger generation:** 3709 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09795 | 76.519 | 73.913 | +4.12% | +0.99% | 0.76x | 5.1 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CAP/USD | 0.098725 | 75.163 | 76.355 | +6.00% | +0.27% | 0.75x | 16.1 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04445 | 64.813 | 59.480 | +3.18% | -0.11% | 1.59x | 11.3 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 4 | FET/USD | 0.0895 | 56.299 | 58.057 | +2.99% | -0.44% | 1.05x | 11.2 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | GRASS/USD | 0.298 | 55.616 | 63.164 | +5.23% | -0.07% | 0.28x | 16.8 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | JTO/USD | 0.15892 | 50.909 | 46.975 | +3.46% | +0.15% | 1.32x | 16.4 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | MORPHO/USD | 1.30955 | 48.912 | 40.262 | +2.10% | +0.97% | 1.38x | 11.8 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02559 | 47.190 | 51.348 | +4.15% | -1.28% | 1.22x | 23.4 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | WEAK 24/100 | EXTREME 89/100 | Do nothing | WATCH |
| 9 | AAVE/USD | 92.91 | 45.812 | 43.806 | +0.27% | +0.05% | 1.17x | 3.2 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AKE/USD | 0.00055515 | 34.377 | 24.912 | +1.82% | +2.58% | 0.66x | 38.5 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | WEAK 32/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.76942 | 31.305 | 31.963 | +0.64% | -0.03% | 0.95x | 33.5 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | PEARL/USD | 1.4611 | 28.506 | 31.843 | +1.56% | +0.01% | 0.66x | 24.0 | 2026-12-10T19:00:16.970262+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 76.355 | 0.098725 | +0.27% | 0.75x |
| 2 | ALGO/USD | 73.913 | 0.09795 | +0.99% | 0.76x |
| 3 | GRASS/USD | 63.164 | 0.298 | -0.07% | 0.28x |
| 4 | STRK/USD | 59.480 | 0.04445 | -0.11% | 1.59x |
| 5 | FET/USD | 58.057 | 0.0895 | -0.44% | 1.05x |
| 6 | XPL/USD | 51.348 | 0.02559 | -1.28% | 1.22x |
| 7 | JTO/USD | 46.975 | 0.15892 | +0.15% | 1.32x |
| 8 | AAVE/USD | 43.806 | 92.91 | +0.05% | 1.17x |
| 9 | MORPHO/USD | 40.262 | 1.30955 | +0.97% | 1.38x |
| 10 | DGAI/USD | 31.963 | 0.76942 | -0.03% | 0.95x |
| 11 | PEARL/USD | 31.843 | 1.4611 | +0.01% | 0.66x |
| 12 | AKE/USD | 24.912 | 0.00055515 | +2.58% | 0.66x |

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

- Persisted scans: 3709; predictions: 34893; observations: 2245991.
- Matured sampled outcomes across 1/6/24/48h: 98458; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48621797504 · **Generation:** 3709 · **Legacy run:** 48621797504
**Main quote time:** 2026-12-10T19:00:25.950851+00:00 · **Legacy report time:** 2026-12-10T19:01:09.532359+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09795 | 76.52 | +0.99% | 0.76x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | CAP/USD | 0.098725 | 75.16 | +0.27% | 0.75x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.04445 | 64.81 | -0.11% | 1.59x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 4 | FET/USD | 0.0895 | 56.30 | -0.44% | 1.05x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | GRASS/USD | 0.298 | 55.62 | -0.07% | 0.28x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 6 | JTO/USD ⭐ | 0.15892 | 50.91 | +0.15% | 1.32x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 7 | MORPHO/USD ⭐ | 1.30955 | 48.91 | +0.97% | 1.38x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 8 | XPL/USD | 0.02559 | 47.19 | -1.28% | 1.22x | WEAK 24/100 | EXTREME 89/100 | Do nothing |
| 9 | AAVE/USD ⭐ | 92.91 | 45.81 | +0.05% | 1.17x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 10 | AKE/USD | 0.00055515 | 34.38 | +2.58% | 0.66x | WEAK 32/100 | EXTREME 94/100 | Do nothing |
| 11 | DGAI/USD | 0.76942 | 31.31 | -0.03% | 0.95x | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | PEARL/USD | 1.4611 | 28.51 | +0.01% | 0.66x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | JTO/USD ⭐ | 0.15892 | 60.59 | +0.15% | 1.32x | 2009 | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 2 | MORPHO/USD ⭐ | 1.31079 | 56.15 | +0.97% | 1.38x | 3257 | STRONG 83/100 | HIGH 67/100 | Watch |
| 3 | AAVE/USD ⭐ | 92.86 | 39.95 | +0.05% | 1.17x | 5029 | MODERATE 55/100 | HIGH 62/100 | Watch |

**Same-run overlap:** JTO/USD, MORPHO/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
