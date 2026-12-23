# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T16:26:09.784407+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51379998606
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c91798bbd863c23cd054f4a2fc9aab8675907c6 (atomic ledger/results publication)
**Ledger generation:** 5173 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00847 | 71.752 | 72.001 | +6.01% | +0.59% | 0.68x | 23.6 | 2026-12-23T16:26:03.655753+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | VVV/USD | 29.723 | 53.854 | 51.568 | +0.54% | +0.64% | 0.91x | 7.4 | 2026-12-23T16:26:03.655753+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.1963 | 49.098 | 62.661 | +7.29% | -2.74% | 1.01x | 29.2 | 2026-12-23T16:26:03.655753+00:00 | Not calibrated | WEAK 25/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1224 | 31.186 | 40.745 | +0.66% | -0.65% | 0.37x | 16.4 | 2026-12-23T16:26:03.655753+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | WLD/USD | 0.2515 | 29.586 | 36.237 | +0.96% | -0.28% | 0.47x | 11.9 | 2026-12-23T16:26:03.655753+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | XTEN/USD | 0.1675 | 14.009 | 15.200 | +0.30% | -0.24% | 1.00x | 35.9 | 2026-12-23T16:26:03.655753+00:00 | Not calibrated | WEAK 2/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.001 | 0.00847 | +0.59% | 0.68x |
| 2 | RIVER/USD | 62.661 | 1.1963 | -2.74% | 1.01x |
| 3 | VVV/USD | 51.568 | 29.723 | +0.64% | 0.91x |
| 4 | ENA/USD | 40.745 | 0.1224 | -0.65% | 0.37x |
| 5 | WLD/USD | 36.237 | 0.2515 | -0.28% | 0.47x |
| 6 | XTEN/USD | 15.200 | 0.1675 | -0.24% | 1.00x |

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

- Persisted scans: 5173; predictions: 49980; observations: 3124225.
- Matured sampled outcomes across 1/6/24/48h: 147292; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1063 (sampled only; not a success-rate estimate).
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

**Writer:** 51379998606 · **Generation:** 5173 · **Legacy run:** 51379998606
**Main quote time:** 2026-12-23T16:26:09.784407+00:00 · **Legacy report time:** 2026-12-23T16:26:53.216669+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00847 | 71.75 | +0.59% | 0.68x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 2 | VVV/USD | 29.723 | 53.85 | +0.64% | 0.91x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 3 | RIVER/USD | 1.1963 | 49.10 | -2.74% | 1.01x | WEAK 25/100 | EXTREME 89/100 | Do nothing |
| 4 | ENA/USD | 0.1224 | 31.19 | -0.65% | 0.37x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | WLD/USD | 0.2515 | 29.59 | -0.28% | 0.47x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 6 | XTEN/USD | 0.1675 | 14.01 | -0.24% | 1.00x | WEAK 2/100 | EXTREME 92/100 | Do nothing |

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
