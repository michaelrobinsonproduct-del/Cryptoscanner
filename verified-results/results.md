# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T10:38:27.906416+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47801510750
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6e9a72ff1623c9fd2a9ad45c6ea3a2047d71f78f (atomic ledger/results publication)
**Ledger generation:** 3377 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.8041 | 91.402 | 84.770 | +4.54% | -1.01% | 2.17x | 4.0 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Watch | WATCH |
| 2 | XMR/USD | 316.72 | 86.788 | 96.188 | +6.20% | -0.29% | 0.20x | 4.4 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0501927 | 83.013 | 69.871 | +2.44% | -0.37% | 2.63x | 4.4 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRX/USD | 0.26616 | 74.417 | 60.090 | +0.89% | -0.13% | 2.95x | 2.3 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1484.96 | 74.016 | 80.605 | +3.79% | -0.59% | 0.64x | 1.9 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.653e-06 | 73.564 | 79.617 | +4.10% | -0.27% | 0.53x | 8.2 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 62.09 | 71.302 | 64.955 | +1.54% | -0.93% | 2.10x | 1.6 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XLM/USD | 0.122454 | 70.895 | 67.900 | +2.34% | -0.33% | 1.46x | 4.9 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 24.511 | 69.893 | 76.938 | +4.45% | -0.87% | 0.73x | 7.3 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ADA/USD | 0.13125 | 68.502 | 64.195 | +1.83% | -0.19% | 1.52x | 7.2 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 47601.3 | 66.891 | 71.799 | +2.62% | -0.51% | 0.76x | 3.1 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | STX/USD | 0.2182 | 60.731 | 69.439 | +6.28% | -0.68% | 0.47x | 13.8 | 2026-12-07T10:38:21.143036+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.188 | 316.72 | -0.29% | 0.20x |
| 2 | XRP/USD | 84.770 | 0.8041 | -1.01% | 2.17x |
| 3 | ETH/USD | 80.605 | 1484.96 | -0.59% | 0.64x |
| 4 | PEPE/USD | 79.617 | 3.653e-06 | -0.27% | 0.53x |
| 5 | VVV/USD | 76.938 | 24.511 | -0.87% | 0.73x |
| 6 | XBT/USD | 71.799 | 47601.3 | -0.51% | 0.76x |
| 7 | XDG/USD | 69.871 | 0.0501927 | -0.37% | 2.63x |
| 8 | STX/USD | 69.439 | 0.2182 | -0.68% | 0.47x |
| 9 | XLM/USD | 67.900 | 0.122454 | -0.33% | 1.46x |
| 10 | SOL/USD | 64.955 | 62.09 | -0.93% | 2.10x |
| 11 | ADA/USD | 64.195 | 0.13125 | -0.19% | 1.52x |
| 12 | TRX/USD | 60.090 | 0.26616 | -0.13% | 2.95x |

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

- Persisted scans: 3377; predictions: 31448; observations: 2048280.
- Matured sampled outcomes across 1/6/24/48h: 89249; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47801510750 · **Generation:** 3377 · **Legacy run:** 47801510750
**Main quote time:** 2026-12-07T10:38:27.906416+00:00 · **Legacy report time:** 2026-12-07T10:39:09.047660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.8041 | 91.40 | -1.01% | 2.17x | STRONG 76/100 | HIGH 65/100 | Watch |
| 2 | XMR/USD | 316.72 | 86.79 | -0.29% | 0.20x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 3 | XDG/USD | 0.0501927 | 83.01 | -0.37% | 2.63x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | TRX/USD | 0.26616 | 74.42 | -0.13% | 2.95x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1484.96 | 74.02 | -0.59% | 0.64x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEPE/USD | 3.653e-06 | 73.56 | -0.27% | 0.53x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 62.09 | 71.30 | -0.93% | 2.10x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | XLM/USD | 0.122454 | 70.90 | -0.33% | 1.46x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 24.511 | 69.89 | -0.87% | 0.73x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | ADA/USD | 0.13125 | 68.50 | -0.19% | 1.52x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 47601.3 | 66.89 | -0.51% | 0.76x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | STX/USD | 0.2182 | 60.73 | -0.68% | 0.47x | WEAK 30/100 | EXTREME 87/100 | Do nothing |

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
