# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T13:25:21.985626+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48790891260
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1104075fbb6a58a53b63d81e0e93c1f75a52e857 (atomic ledger/results publication)
**Ledger generation:** 3796 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.108836 | 91.368 | 81.156 | +8.50% | +2.33% | 0.86x | 6.0 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SENT/USD | 0.024826 | 80.612 | 70.608 | +6.96% | +0.33% | 1.84x | 10.5 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0964 | 76.438 | 62.990 | +3.77% | -0.31% | 12.50x | 10.4 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.326 | 75.834 | 76.122 | +7.27% | +0.71% | 0.62x | 18.4 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.119543 | 70.926 | 63.136 | +1.92% | +0.00% | 1.78x | 2.0 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5504 | 69.807 | 55.532 | +3.25% | -0.15% | 2.95x | 1.8 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.08069 | 67.406 | 70.790 | +7.83% | -3.68% | 3.51x | 26.0 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.6288 | 67.365 | 55.064 | +0.39% | -0.01% | 2.24x | 5.3 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 37.03 | 66.363 | 73.078 | +2.78% | -0.54% | 0.60x | 2.7 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 4.6712 | 62.567 | 69.800 | +6.61% | -0.14% | 0.35x | 16.3 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | FHE/USD | 0.01922 | 60.988 | 65.422 | +7.25% | -0.72% | 0.92x | 20.8 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | WEAK 25/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | GBP/USD | 1.2952 | 59.498 | 57.477 | +0.37% | -0.03% | 1.22x | 0.2 | 2026-12-11T13:25:15.278038+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 81.156 | 0.108836 | +2.33% | 0.86x |
| 2 | GRASS/USD | 76.122 | 0.326 | +0.71% | 0.62x |
| 3 | LTC/USD | 73.078 | 37.03 | -0.54% | 0.60x |
| 4 | TRUST/USD | 70.790 | 0.08069 | -3.68% | 3.51x |
| 5 | SENT/USD | 70.608 | 0.024826 | +0.33% | 1.84x |
| 6 | PIEVERSE/USD | 69.800 | 4.6712 | -0.14% | 0.35x |
| 7 | FHE/USD | 65.422 | 0.01922 | -0.72% | 0.92x |
| 8 | XLM/USD | 63.136 | 0.119543 | +0.00% | 1.78x |
| 9 | ENA/USD | 62.990 | 0.0964 | -0.31% | 12.50x |
| 10 | GBP/USD | 57.477 | 1.2952 | -0.03% | 1.22x |
| 11 | DOT/USD | 55.532 | 0.5504 | -0.15% | 2.95x |
| 12 | NEAR/USD | 55.064 | 2.6288 | -0.01% | 2.24x |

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

- Persisted scans: 3796; predictions: 35803; observations: 2297759.
- Matured sampled outcomes across 1/6/24/48h: 102383; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48790891260 · **Generation:** 3796 · **Legacy run:** 48790891260
**Main quote time:** 2026-12-11T13:25:21.985626+00:00 · **Legacy report time:** 2026-12-11T13:26:07.428303+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.108836 | 91.37 | +2.33% | 0.86x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | SENT/USD ⭐ | 0.024826 | 80.61 | +0.33% | 1.84x | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 3 | ENA/USD | 0.0964 | 76.44 | -0.31% | 12.50x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 4 | GRASS/USD | 0.326 | 75.83 | +0.71% | 0.62x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD | 0.119543 | 70.93 | +0.00% | 1.78x | STRONG 70/100 | HIGH 55/100 | Watch |
| 6 | DOT/USD | 0.5504 | 69.81 | -0.15% | 2.95x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | TRUST/USD | 0.08069 | 67.41 | -3.68% | 3.51x | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing |
| 8 | NEAR/USD | 2.6288 | 67.37 | -0.01% | 2.24x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 37.03 | 66.36 | -0.54% | 0.60x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | PIEVERSE/USD | 4.6712 | 62.57 | -0.14% | 0.35x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 11 | FHE/USD | 0.01922 | 60.99 | -0.72% | 0.92x | WEAK 25/100 | EXTREME 92/100 | Do nothing |
| 12 | GBP/USD | 1.2952 | 59.50 | -0.03% | 1.22x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024798 | 75.31 | +0.33% | 1.84x | 4167 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
