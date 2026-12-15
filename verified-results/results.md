# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T15:09:06.035476+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49571002797
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55014e2f3532f2c63e62ddab9155e4c4ff15874b (atomic ledger/results publication)
**Ledger generation:** 4259 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09866 | 90.873 | 95.436 | +8.42% | +0.08% | 0.50x | 9.1 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CC/USD | 0.07394 | 89.068 | 75.750 | +5.70% | -0.34% | 4.36x | 6.8 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5401 | 73.383 | 74.482 | +5.90% | +0.58% | 0.60x | 5.9 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | QNT/USD | 115.51 | 62.843 | 71.029 | +3.89% | -0.08% | 0.22x | 6.9 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03493 | 62.197 | 58.539 | +1.51% | -0.37% | 1.55x | 2.9 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CAP/USD | 0.137691 | 59.879 | 66.121 | +7.21% | -2.09% | 1.42x | 40.1 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | WEAK 35/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3681.1 | 56.909 | 41.882 | +0.94% | +0.01% | 3.26x | 0.3 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1412 | 55.492 | 61.068 | +5.29% | -0.99% | 0.94x | 14.2 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | WEAK 28/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | PAXG/USD | 3675.23 | 54.737 | 39.959 | +0.89% | -0.04% | 6.52x | 1.6 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 10 | MON/USD | 0.00762 | 54.276 | 61.073 | +4.81% | -0.39% | 0.52x | 26.4 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | LINK/USD | 6.92281 | 52.573 | 55.104 | +0.48% | -0.59% | 1.04x | 6.5 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | INJ/USD | 4.758 | 50.470 | 59.633 | +2.92% | -1.15% | 0.66x | 6.3 | 2026-12-15T15:08:57.067401+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.436 | 0.09866 | +0.08% | 0.50x |
| 2 | CC/USD | 75.750 | 0.07394 | -0.34% | 4.36x |
| 3 | PEARL/USD | 74.482 | 1.5401 | +0.58% | 0.60x |
| 4 | QNT/USD | 71.029 | 115.51 | -0.08% | 0.22x |
| 5 | CAP/USD | 66.121 | 0.137691 | -2.09% | 1.42x |
| 6 | MON/USD | 61.073 | 0.00762 | -0.39% | 0.52x |
| 7 | PONS/USD | 61.068 | 0.1412 | -0.99% | 0.94x |
| 8 | INJ/USD | 59.633 | 4.758 | -1.15% | 0.66x |
| 9 | NIGHT/USD | 58.539 | 0.03493 | -0.37% | 1.55x |
| 10 | LINK/USD | 55.104 | 6.92281 | -0.59% | 1.04x |
| 11 | XAUT/USD | 41.882 | 3681.1 | +0.01% | 3.26x |
| 12 | PAXG/USD | 39.959 | 3675.23 | -0.04% | 6.52x |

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

- Persisted scans: 4259; predictions: 41020; observations: 2575868.
- Matured sampled outcomes across 1/6/24/48h: 121793; gap abstentions: 37703. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49571002797 · **Generation:** 4259 · **Legacy run:** 49571002797
**Main quote time:** 2026-12-15T15:09:06.035476+00:00 · **Legacy report time:** 2026-12-15T15:09:33.002265+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09866 | 90.87 | +0.08% | 0.50x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 2 | CC/USD | 0.07394 | 89.07 | -0.34% | 4.36x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | PEARL/USD | 1.5401 | 73.38 | +0.58% | 0.60x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 4 | QNT/USD | 115.51 | 62.84 | -0.08% | 0.22x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.03493 | 62.20 | -0.37% | 1.55x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | CAP/USD | 0.137691 | 59.88 | -2.09% | 1.42x | WEAK 35/100 | EXTREME 87/100 | Do nothing |
| 7 | XAUT/USD | 3681.1 | 56.91 | +0.01% | 3.26x | STRONG 73/100 | HIGH 60/100 | Watch |
| 8 | PONS/USD | 0.1412 | 55.49 | -0.99% | 0.94x | WEAK 28/100 | EXTREME 86/100 | Do nothing |
| 9 | PAXG/USD | 3675.23 | 54.74 | -0.04% | 6.52x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 10 | MON/USD | 0.00762 | 54.28 | -0.39% | 0.52x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 11 | LINK/USD | 6.92281 | 52.57 | -0.59% | 1.04x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | INJ/USD | 4.758 | 50.47 | -1.15% | 0.66x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04435 | 86.98 | +3.00% | 1.07x | 9144 | MODERATE 68/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
