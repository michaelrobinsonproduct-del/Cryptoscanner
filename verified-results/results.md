# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T17:05:02.125899+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47873220286
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 959b71e96774e8a35c2f6f98cd4a0c2de1a136fc (atomic ledger/results publication)
**Ledger generation:** 3415 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 310.54 | 92.322 | 80.997 | +4.13% | -0.73% | 3.46x | 5.8 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.7637 | 69.492 | 61.580 | +8.38% | -0.36% | 1.97x | 42.9 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 3 | XLM/USD | 0.12178 | 68.370 | 60.697 | +1.77% | -1.47% | 5.24x | 5.0 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.02581 | 67.856 | 72.171 | +10.21% | +0.60% | 0.27x | 15.5 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | VVV/USD | 24.09 | 66.501 | 64.639 | +2.66% | -0.08% | 1.23x | 9.1 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78452 | 66.370 | 68.496 | +1.99% | -0.65% | 1.11x | 0.9 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4617 | 66.338 | 64.492 | +5.23% | +0.04% | 1.16x | 12.3 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.604e-06 | 64.306 | 71.177 | +2.71% | -0.36% | 0.49x | 5.5 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 47259.7 | 63.159 | 67.310 | +1.88% | -0.05% | 0.61x | 1.8 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1445.55 | 57.436 | 62.231 | +1.04% | -0.40% | 0.72x | 0.1 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.265299 | 55.576 | 58.725 | +0.56% | -0.02% | 0.69x | 0.5 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 3.265e-06 | 47.703 | 34.078 | +0.93% | -0.27% | 4.55x | 9.2 | 2026-12-07T17:04:53.543035+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 80.997 | 310.54 | -0.73% | 3.46x |
| 2 | XPL/USD | 72.171 | 0.02581 | +0.60% | 0.27x |
| 3 | PEPE/USD | 71.177 | 3.604e-06 | -0.36% | 0.49x |
| 4 | XRP/USD | 68.496 | 0.78452 | -0.65% | 1.11x |
| 5 | XBT/USD | 67.310 | 47259.7 | -0.05% | 0.61x |
| 6 | VVV/USD | 64.639 | 24.09 | -0.08% | 1.23x |
| 7 | PEARL/USD | 64.492 | 1.4617 | +0.04% | 1.16x |
| 8 | ETH/USD | 62.231 | 1445.55 | -0.40% | 0.72x |
| 9 | PIEVERSE/USD | 61.580 | 3.7637 | -0.36% | 1.97x |
| 10 | XLM/USD | 60.697 | 0.12178 | -1.47% | 5.24x |
| 11 | TRX/USD | 58.725 | 0.265299 | -0.02% | 0.69x |
| 12 | SHIB/USD | 34.078 | 3.265e-06 | -0.27% | 4.55x |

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

- Persisted scans: 3415; predictions: 31904; observations: 2071254.
- Matured sampled outcomes across 1/6/24/48h: 90970; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 624 (sampled only; not a success-rate estimate).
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

**Writer:** 47873220286 · **Generation:** 3415 · **Legacy run:** 47873220286
**Main quote time:** 2026-12-07T17:05:02.125899+00:00 · **Legacy report time:** 2026-12-07T17:05:38.397638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 310.54 | 92.32 | -0.73% | 3.46x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | PIEVERSE/USD | 3.7637 | 69.49 | -0.36% | 1.97x | WEAK 40/100 | VERY_HIGH 83/100 | Watch |
| 3 | XLM/USD | 0.12178 | 68.37 | -1.47% | 5.24x | MODERATE 64/100 | HIGH 65/100 | Do nothing |
| 4 | XPL/USD | 0.02581 | 67.86 | +0.60% | 0.27x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 5 | VVV/USD | 24.09 | 66.50 | -0.08% | 1.23x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.78452 | 66.37 | -0.65% | 1.11x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | PEARL/USD | 1.4617 | 66.34 | +0.04% | 1.16x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 8 | PEPE/USD | 3.604e-06 | 64.31 | -0.36% | 0.49x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 47259.7 | 63.16 | -0.05% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1445.55 | 57.44 | -0.40% | 0.72x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.265299 | 55.58 | -0.02% | 0.69x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SHIB/USD | 3.265e-06 | 47.70 | -0.27% | 4.55x | MODERATE 54/100 | HIGH 66/100 | Watch |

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
