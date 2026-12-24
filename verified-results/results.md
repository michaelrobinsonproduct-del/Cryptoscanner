# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T18:30:27.327004+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51643323228
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d7ef8eba8913ceb4df247e3bae8b890d13486195 (atomic ledger/results publication)
**Ledger generation:** 5300 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48865.7 | 85.823 | 82.706 | +3.96% | -0.60% | 1.61x | 0.0 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.00301 | 85.373 | 87.239 | +7.81% | -0.40% | 1.01x | 10.0 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZEC/USD | 767.08 | 85.233 | 96.869 | +7.78% | -1.19% | 0.43x | 6.3 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | XRP/USD | 0.80924 | 84.773 | 86.368 | +4.52% | -0.63% | 1.15x | 0.5 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XLM/USD | 0.11907 | 83.447 | 69.578 | +3.35% | -0.23% | 4.56x | 2.4 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11209 | 83.408 | 68.453 | +2.99% | -0.01% | 3.12x | 7.1 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1556.32 | 76.263 | 69.555 | +2.08% | -0.73% | 2.04x | 0.1 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | VVV/USD | 33.298 | 76.156 | 71.844 | +2.77% | -0.67% | 1.76x | 5.1 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 390.28 | 73.752 | 72.327 | +3.19% | +0.64% | 0.82x | 10.0 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0500321 | 69.920 | 57.931 | +0.59% | -0.60% | 3.95x | 2.4 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5793 | 69.760 | 61.709 | +1.08% | -0.86% | 2.23x | 1.7 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BABY/USD | 0.005104 | 66.487 | 68.460 | +10.00% | +0.51% | 0.55x | 17.7 | 2026-12-24T18:30:19.648230+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.869 | 767.08 | -1.19% | 0.43x |
| 2 | PUMP/USD | 87.239 | 0.00301 | -0.40% | 1.01x |
| 3 | XRP/USD | 86.368 | 0.80924 | -0.63% | 1.15x |
| 4 | XBT/USD | 82.706 | 48865.7 | -0.60% | 1.61x |
| 5 | XMR/USD | 72.327 | 390.28 | +0.64% | 0.82x |
| 6 | VVV/USD | 71.844 | 33.298 | -0.67% | 1.76x |
| 7 | XLM/USD | 69.578 | 0.11907 | -0.23% | 4.56x |
| 8 | ETH/USD | 69.555 | 1556.32 | -0.73% | 2.04x |
| 9 | BABY/USD | 68.460 | 0.005104 | +0.51% | 0.55x |
| 10 | ALGO/USD | 68.453 | 0.11209 | -0.01% | 3.12x |
| 11 | SUI/USD | 61.709 | 0.5793 | -0.86% | 2.23x |
| 12 | XDG/USD | 57.931 | 0.0500321 | -0.60% | 3.95x |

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

- Persisted scans: 5300; predictions: 51342; observations: 3200712.
- Matured sampled outcomes across 1/6/24/48h: 152022; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1122 (sampled only; not a success-rate estimate).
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

**Writer:** 51643323228 · **Generation:** 5300 · **Legacy run:** 51643323228
**Main quote time:** 2026-12-24T18:30:27.327004+00:00 · **Legacy report time:** 2026-12-24T18:30:46.917213+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48865.7 | 85.82 | -0.60% | 1.61x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.00301 | 85.37 | -0.40% | 1.01x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD | 767.08 | 85.23 | -1.19% | 0.43x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 4 | XRP/USD | 0.80924 | 84.77 | -0.63% | 1.15x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | XLM/USD | 0.11907 | 83.45 | -0.23% | 4.56x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.11209 | 83.41 | -0.01% | 3.12x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1556.32 | 76.26 | -0.73% | 2.04x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | VVV/USD | 33.298 | 76.16 | -0.67% | 1.76x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 390.28 | 73.75 | +0.64% | 0.82x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.0500321 | 69.92 | -0.60% | 3.95x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.5793 | 69.76 | -0.86% | 2.23x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 12 | BABY/USD | 0.005104 | 66.49 | +0.51% | 0.55x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |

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
