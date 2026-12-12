# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T15:45:07.406745+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48992742772
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d9e09fe20fb7dd9a3e59933e00ed1d73481d9d0 (atomic ledger/results publication)
**Ledger generation:** 3914 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78516 | 76.464 | 64.692 | +1.43% | -0.02% | 2.19x | 0.6 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 48079.7 | 74.714 | 72.097 | +2.44% | -0.09% | 1.31x | 0.0 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1471.74 | 73.251 | 66.050 | +1.58% | -0.10% | 1.77x | 0.1 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.94 | 69.883 | 61.216 | +1.13% | -0.07% | 1.90x | 3.5 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.0994 | 66.073 | 56.618 | +3.22% | -0.40% | 2.15x | 20.1 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ZEC/USD | 733.8 | 60.694 | 69.487 | +2.35% | -0.27% | 0.25x | 3.9 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | FLR/USD | 0.004242 | 59.634 | 67.790 | +5.71% | -0.70% | 0.54x | 7.1 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | LTC/USD | 39.43 | 59.241 | 66.405 | +1.99% | -0.81% | 0.69x | 5.1 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.125748 | 57.868 | 43.344 | +0.52% | -0.10% | 11.25x | 7.0 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.0471 | 55.340 | 40.764 | +1.01% | -0.08% | 3.36x | 4.2 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5862 | 51.115 | 55.002 | +1.56% | -0.14% | 0.68x | 1.7 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 60.05 | 47.605 | 56.143 | +0.40% | -0.12% | 0.20x | 3.3 | 2026-12-12T15:44:58.671659+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 72.097 | 48079.7 | -0.09% | 1.31x |
| 2 | ZEC/USD | 69.487 | 733.8 | -0.27% | 0.25x |
| 3 | FLR/USD | 67.790 | 0.004242 | -0.70% | 0.54x |
| 4 | LTC/USD | 66.405 | 39.43 | -0.81% | 0.69x |
| 5 | ETH/USD | 66.050 | 1471.74 | -0.10% | 1.77x |
| 6 | XRP/USD | 64.692 | 0.78516 | -0.02% | 2.19x |
| 7 | SOL/USD | 61.216 | 57.94 | -0.07% | 1.90x |
| 8 | ENA/USD | 56.618 | 0.0994 | -0.40% | 2.15x |
| 9 | HYPE/USD | 56.143 | 60.05 | -0.12% | 0.20x |
| 10 | SUI/USD | 55.002 | 0.5862 | -0.14% | 0.68x |
| 11 | ADA/USD | 43.344 | 0.125748 | -0.10% | 11.25x |
| 12 | HBAR/USD | 40.764 | 0.0471 | -0.08% | 3.36x |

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

- Persisted scans: 3914; predictions: 37205; observations: 2368599.
- Matured sampled outcomes across 1/6/24/48h: 107946; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 838 (sampled only; not a success-rate estimate).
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

**Writer:** 48992742772 · **Generation:** 3914 · **Legacy run:** 48992742772
**Main quote time:** 2026-12-12T15:45:07.406745+00:00 · **Legacy report time:** 2026-12-12T15:45:40.843496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.78516 | 76.46 | -0.02% | 2.19x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 48079.7 | 74.71 | -0.09% | 1.31x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1471.74 | 73.25 | -0.10% | 1.77x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.94 | 69.88 | -0.07% | 1.90x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.0994 | 66.07 | -0.40% | 2.15x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 6 | ZEC/USD | 733.8 | 60.69 | -0.27% | 0.25x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | FLR/USD | 0.004242 | 59.63 | -0.70% | 0.54x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 8 | LTC/USD | 39.43 | 59.24 | -0.81% | 0.69x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD | 0.125748 | 57.87 | -0.10% | 11.25x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | HBAR/USD | 0.0471 | 55.34 | -0.08% | 3.36x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | SUI/USD | 0.5862 | 51.11 | -0.14% | 0.68x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HYPE/USD | 60.05 | 47.60 | -0.12% | 0.20x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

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
