# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:38:15.111464+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49447884081
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5922d6370e9ab2db30bd886492a296cd384a683d (atomic ledger/results publication)
**Ledger generation:** 4192 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00757 | 76.736 | 63.913 | +4.13% | +1.88% | 1.34x | 13.2 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.04279 | 63.392 | 61.292 | +4.01% | +0.19% | 1.12x | 2.3 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ETH/USD | 1387.29 | 61.652 | 56.851 | +0.27% | +0.10% | 1.43x | 0.1 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.74749 | 60.112 | 56.915 | +0.28% | +0.10% | 1.27x | 0.1 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRX/USD | 0.279125 | 55.699 | 40.809 | +0.32% | +0.12% | 2.43x | 1.1 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | QNT/USD | 113.69 | 48.280 | 55.531 | +2.25% | +0.38% | 0.08x | 6.2 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4705 | 44.779 | 35.727 | +1.11% | +1.45% | 1.18x | 14.3 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | CAP/USD | 0.129326 | 44.411 | 39.178 | +0.70% | -0.09% | 1.57x | 7.0 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09173 | 43.343 | 45.964 | +0.80% | +0.25% | 0.61x | 9.8 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.83502 | 36.047 | 37.291 | +0.60% | -0.51% | 1.13x | 23.4 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3668.7 | 33.152 | 36.477 | +0.59% | +0.46% | 0.44x | 1.4 | 2026-12-15T02:38:07.043188+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 63.913 | 0.00757 | +1.88% | 1.34x |
| 2 | FIGHT/USD | 61.292 | 0.04279 | +0.19% | 1.12x |
| 3 | XRP/USD | 56.915 | 0.74749 | +0.10% | 1.27x |
| 4 | ETH/USD | 56.851 | 1387.29 | +0.10% | 1.43x |
| 5 | QNT/USD | 55.531 | 113.69 | +0.38% | 0.08x |
| 6 | ALGO/USD | 45.964 | 0.09173 | +0.25% | 0.61x |
| 7 | TRX/USD | 40.809 | 0.279125 | +0.12% | 2.43x |
| 8 | CAP/USD | 39.178 | 0.129326 | -0.09% | 1.57x |
| 9 | DGAI/USD | 37.291 | 0.83502 | -0.51% | 1.13x |
| 10 | XAUT/USD | 36.477 | 3668.7 | +0.46% | 0.44x |
| 11 | PEARL/USD | 35.727 | 1.4705 | +1.45% | 1.18x |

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

- Persisted scans: 4192; predictions: 40263; observations: 2535930.
- Matured sampled outcomes across 1/6/24/48h: 120211; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49447884081 · **Generation:** 4192 · **Legacy run:** 49447884081
**Main quote time:** 2026-12-15T02:38:15.111464+00:00 · **Legacy report time:** 2026-12-15T02:38:44.078360+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00757 | 76.74 | +1.88% | 1.34x | STRONG 88/100 | HIGH 61/100 | Watch |
| 2 | FIGHT/USD ⭐ | 0.04279 | 63.39 | +0.19% | 1.12x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | ETH/USD ⭐ | 1387.29 | 61.65 | +0.10% | 1.43x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.74749 | 60.11 | +0.10% | 1.27x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 5 | TRX/USD ⭐ | 0.279125 | 55.70 | +0.12% | 2.43x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | QNT/USD | 113.69 | 48.28 | +0.38% | 0.08x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEARL/USD | 1.4705 | 44.78 | +1.45% | 1.18x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 8 | CAP/USD | 0.129326 | 44.41 | -0.09% | 1.57x | WEAK 42/100 | HIGH 61/100 | Watch |
| 9 | ALGO/USD | 0.09173 | 43.34 | +0.25% | 0.61x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | DGAI/USD | 0.83502 | 36.05 | -0.51% | 1.13x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | XAUT/USD | 3668.7 | 33.15 | +0.46% | 0.44x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00756 | 83.85 | +1.88% | 1.34x | 7015 | STRONG 87/100 | HIGH 67/100 | Watch |
| 2 | FIGHT/USD ⭐ | 0.04279 | 73.66 | +0.19% | 1.12x | 2679 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 3 | HYPE/USD | 61.06 | 61.41 | +0.64% | 5.88x | 14483 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.74835 | 57.89 | +0.10% | 1.27x | 23842 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1387.18 | 57.02 | +0.10% | 1.43x | 40619 | STRONG 74/100 | HIGH 55/100 | Watch |
| 6 | TRX/USD ⭐ | 0.279137 | 49.77 | +0.12% | 2.43x | 4381 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, FIGHT/USD, ETH/USD, XRP/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
