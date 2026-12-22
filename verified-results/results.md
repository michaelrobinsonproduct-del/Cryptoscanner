# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T05:32:42.218340+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50980662680
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 32124f65f240d59bf35e13462a8b8be25b9797f3 (atomic ledger/results publication)
**Ledger generation:** 4975 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3145 | 60.332 | 68.655 | +7.16% | -2.00% | 1.17x | 15.9 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | WEAK 35/100 | EXTREME 90/100 | Do nothing | WATCH |
| 2 | CC/USD | 0.08173 | 57.681 | 45.717 | +1.83% | -0.61% | 7.79x | 6.1 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15101 | 56.809 | 66.148 | +2.25% | -0.36% | 0.24x | 9.3 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | BCH/USD | 179 | 54.381 | 43.942 | +1.45% | -0.91% | 8.43x | 7.3 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 29.45 | 52.999 | 57.790 | +1.17% | -1.11% | 1.08x | 8.8 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4452 | 50.714 | 47.687 | +1.84% | -0.08% | 1.34x | 0.7 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 7 | DCR/USD | 7.423 | 46.551 | 38.780 | +1.68% | -0.07% | 1.81x | 9.4 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00039484 | 42.309 | 29.829 | +1.01% | -0.50% | 5.81x | 16.2 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | INJ/USD | 4.922 | 23.316 | 34.878 | +0.35% | -1.48% | 0.59x | 6.1 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | WEAK 17/100 | EXTREME 85/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.095824 | 22.667 | 30.819 | +0.33% | -0.19% | 0.28x | 6.1 | 2026-12-22T05:32:33.490647+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 68.655 | 0.3145 | -2.00% | 1.17x |
| 2 | ONDO/USD | 66.148 | 0.15101 | -0.36% | 0.24x |
| 3 | VVV/USD | 57.790 | 29.45 | -1.11% | 1.08x |
| 4 | PEARL/USD | 47.687 | 1.4452 | -0.08% | 1.34x |
| 5 | CC/USD | 45.717 | 0.08173 | -0.61% | 7.79x |
| 6 | BCH/USD | 43.942 | 179 | -0.91% | 8.43x |
| 7 | DCR/USD | 38.780 | 7.423 | -0.07% | 1.81x |
| 8 | INJ/USD | 34.878 | 4.922 | -1.48% | 0.59x |
| 9 | CAP/USD | 30.819 | 0.095824 | -0.19% | 0.28x |
| 10 | AKE/USD | 29.829 | 0.00039484 | -0.50% | 5.81x |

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

- Persisted scans: 4975; predictions: 48405; observations: 3006014.
- Matured sampled outcomes across 1/6/24/48h: 142085; gap abstentions: 48632. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50980662680 · **Generation:** 4975 · **Legacy run:** 50980662680
**Main quote time:** 2026-12-22T05:32:42.218340+00:00 · **Legacy report time:** 2026-12-22T05:33:30.742602+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3145 | 60.33 | -2.00% | 1.17x | WEAK 35/100 | EXTREME 90/100 | Do nothing |
| 2 | CC/USD | 0.08173 | 57.68 | -0.61% | 7.79x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 3 | ONDO/USD | 0.15101 | 56.81 | -0.36% | 0.24x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | BCH/USD | 179 | 54.38 | -0.91% | 8.43x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 29.45 | 53.00 | -1.11% | 1.08x | WEAK 36/100 | VERY_HIGH 72/100 | Watch |
| 6 | PEARL/USD | 1.4452 | 50.71 | -0.08% | 1.34x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 7 | DCR/USD | 7.423 | 46.55 | -0.07% | 1.81x | WEAK 43/100 | HIGH 66/100 | Watch |
| 8 | AKE/USD | 0.00039484 | 42.31 | -0.50% | 5.81x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 9 | INJ/USD | 4.922 | 23.32 | -1.48% | 0.59x | WEAK 17/100 | EXTREME 85/100 | Do nothing |
| 10 | CAP/USD | 0.095824 | 22.67 | -0.19% | 0.28x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
