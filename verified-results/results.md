# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T18:43:56.139332+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47893232901
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 230fd2127c8323da4656e0e2b191cda04fbe82fc (atomic ledger/results publication)
**Ledger generation:** 3425 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 322.11 | 93.769 | 96.115 | +8.01% | +0.28% | 0.62x | 7.8 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79449 | 87.761 | 77.952 | +3.29% | -1.04% | 5.88x | 0.1 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Watch | WATCH |
| 3 | VVV/USD | 25.047 | 86.387 | 91.263 | +6.74% | -1.27% | 1.15x | 9.6 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1469 | 79.948 | 73.705 | +2.68% | -0.51% | 1.88x | 0.1 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 47877.9 | 77.140 | 77.507 | +3.22% | -0.57% | 1.25x | 0.0 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.664e-06 | 75.261 | 83.188 | +4.42% | -0.68% | 0.55x | 5.5 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XPL/USD | 0.02549 | 71.512 | 71.917 | +8.84% | -3.08% | 11.35x | 15.7 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5893 | 69.045 | 57.373 | +0.46% | -0.62% | 2.48x | 1.7 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 3.82 | 66.889 | 66.450 | +10.00% | +0.24% | 0.93x | 32.1 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | MON/USD | 0.00787 | 64.417 | 69.445 | +5.78% | -0.38% | 0.69x | 12.7 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.122832 | 64.276 | 67.597 | +2.65% | -0.77% | 1.06x | 3.7 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0492787 | 63.714 | 58.975 | +0.57% | -0.47% | 1.71x | 0.1 | 2026-12-07T18:43:49.724507+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.115 | 322.11 | +0.28% | 0.62x |
| 2 | VVV/USD | 91.263 | 25.047 | -1.27% | 1.15x |
| 3 | PEPE/USD | 83.188 | 3.664e-06 | -0.68% | 0.55x |
| 4 | XRP/USD | 77.952 | 0.79449 | -1.04% | 5.88x |
| 5 | XBT/USD | 77.507 | 47877.9 | -0.57% | 1.25x |
| 6 | ETH/USD | 73.705 | 1469 | -0.51% | 1.88x |
| 7 | XPL/USD | 71.917 | 0.02549 | -3.08% | 11.35x |
| 8 | MON/USD | 69.445 | 0.00787 | -0.38% | 0.69x |
| 9 | XLM/USD | 67.597 | 0.122832 | -0.77% | 1.06x |
| 10 | PIEVERSE/USD | 66.450 | 3.82 | +0.24% | 0.93x |
| 11 | XDG/USD | 58.975 | 0.0492787 | -0.47% | 1.71x |
| 12 | SUI/USD | 57.373 | 0.5893 | -0.62% | 2.48x |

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

- Persisted scans: 3425; predictions: 32024; observations: 2077234.
- Matured sampled outcomes across 1/6/24/48h: 91423; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 628 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47893232901 · **Generation:** 3425 · **Legacy run:** 47893232901
**Main quote time:** 2026-12-07T18:43:56.139332+00:00 · **Legacy report time:** 2026-12-07T18:44:39.016983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 322.11 | 93.77 | +0.28% | 0.62x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | XRP/USD | 0.79449 | 87.76 | -1.04% | 5.88x | STRONG 74/100 | HIGH 65/100 | Watch |
| 3 | VVV/USD | 25.047 | 86.39 | -1.27% | 1.15x | MODERATE 53/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | ETH/USD | 1469 | 79.95 | -0.51% | 1.88x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 47877.9 | 77.14 | -0.57% | 1.25x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | PEPE/USD | 3.664e-06 | 75.26 | -0.68% | 0.55x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | XPL/USD | 0.02549 | 71.51 | -3.08% | 11.35x | MODERATE 61/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.5893 | 69.05 | -0.62% | 2.48x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | PIEVERSE/USD | 3.82 | 66.89 | +0.24% | 0.93x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 10 | MON/USD | 0.00787 | 64.42 | -0.38% | 0.69x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 11 | XLM/USD | 0.122832 | 64.28 | -0.77% | 1.06x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.0492787 | 63.71 | -0.47% | 1.71x | MODERATE 52/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02283 | 81.80 | +0.85% | 2.41x | 4573 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
