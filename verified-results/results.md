# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T18:25:38.066816+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47553017268
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b8916cca324eaa7ed7d63455e53a88a4e081b4ca (atomic ledger/results publication)
**Ledger generation:** 3154 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.993e-06 | 91.147 | 96.660 | +7.62% | -0.27% | 0.58x | 6.7 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XLM/USD | 0.10938 | 87.986 | 90.528 | +5.43% | -0.36% | 0.93x | 5.0 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 24.064 | 87.698 | 94.814 | +11.31% | -1.22% | 0.90x | 10.4 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 4 | HBAR/USD | 0.04616 | 82.088 | 85.778 | +4.86% | -0.32% | 0.79x | 6.5 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CT/USD | 0.1377 | 72.070 | 62.458 | +10.96% | -1.08% | 7.11x | 29.1 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7422 | 69.488 | 76.873 | +7.69% | -0.84% | 0.68x | 9.4 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0886 | 66.146 | 73.348 | +4.24% | -1.11% | 0.84x | 22.6 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.74196 | 60.047 | 60.772 | +0.90% | +0.20% | 0.83x | 1.1 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CC/USD | 0.06557 | 58.772 | 58.534 | +1.58% | -1.77% | 1.91x | 6.1 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | MODERATE 49/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | BILL/USD | 0.003361 | 58.061 | 64.776 | +5.69% | -0.91% | 0.78x | 14.9 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | UNI/USD | 3.7477 | 55.721 | 57.522 | +0.78% | -0.96% | 1.30x | 5.9 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | WEAK 38/100 | HIGH 61/100 | Watch | WATCH |
| 12 | USELESS/USD | 0.07298 | 55.024 | 71.105 | +6.63% | -1.89% | 0.34x | 27.4 | 2026-12-05T18:25:31.394448+00:00 | Not calibrated | WEAK 23/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 96.660 | 2.993e-06 | -0.27% | 0.58x |
| 2 | VVV/USD | 94.814 | 24.064 | -1.22% | 0.90x |
| 3 | XLM/USD | 90.528 | 0.10938 | -0.36% | 0.93x |
| 4 | HBAR/USD | 85.778 | 0.04616 | -0.32% | 0.79x |
| 5 | TRUMP/USD | 76.873 | 0.7422 | -0.84% | 0.68x |
| 6 | ENA/USD | 73.348 | 0.0886 | -1.11% | 0.84x |
| 7 | USELESS/USD | 71.105 | 0.07298 | -1.89% | 0.34x |
| 8 | BILL/USD | 64.776 | 0.003361 | -0.91% | 0.78x |
| 9 | CT/USD | 62.458 | 0.1377 | -1.08% | 7.11x |
| 10 | XRP/USD | 60.772 | 0.74196 | +0.20% | 0.83x |
| 11 | CC/USD | 58.534 | 0.06557 | -1.77% | 1.91x |
| 12 | UNI/USD | 57.522 | 3.7477 | -0.96% | 1.30x |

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

- Persisted scans: 3154; predictions: 28813; observations: 1912824.
- Matured sampled outcomes across 1/6/24/48h: 79979; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 425 (sampled only; not a success-rate estimate).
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

**Writer:** 47553017268 · **Generation:** 3154 · **Legacy run:** 47553017268
**Main quote time:** 2026-12-05T18:25:38.066816+00:00 · **Legacy report time:** 2026-12-05T18:26:12.154389+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 2.993e-06 | 91.15 | -0.27% | 0.58x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | XLM/USD | 0.10938 | 87.99 | -0.36% | 0.93x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD | 24.064 | 87.70 | -1.22% | 0.90x | WEAK 44/100 | VERY_HIGH 78/100 | Do nothing |
| 4 | HBAR/USD | 0.04616 | 82.09 | -0.32% | 0.79x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | CT/USD | 0.1377 | 72.07 | -1.08% | 7.11x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 6 | TRUMP/USD | 0.7422 | 69.49 | -0.84% | 0.68x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 7 | ENA/USD | 0.0886 | 66.15 | -1.11% | 0.84x | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing |
| 8 | XRP/USD | 0.74196 | 60.05 | +0.20% | 0.83x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | CC/USD | 0.06557 | 58.77 | -1.77% | 1.91x | MODERATE 49/100 | HIGH 65/100 | Do nothing |
| 10 | BILL/USD | 0.003361 | 58.06 | -0.91% | 0.78x | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | UNI/USD | 3.7477 | 55.72 | -0.96% | 1.30x | WEAK 38/100 | HIGH 61/100 | Watch |
| 12 | USELESS/USD | 0.07298 | 55.02 | -1.89% | 0.34x | WEAK 23/100 | EXTREME 92/100 | Do nothing |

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
