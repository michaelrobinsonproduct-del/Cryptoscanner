# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T04:05:11.430898+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47476200282
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 847ead1a6c246c44b86a16a196b0ea8cd4454103 (atomic ledger/results publication)
**Ledger generation:** 3080 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STABLE/USD | 0.02167 | 69.604 | 58.933 | +10.39% | +2.07% | 1.03x | 37.0 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | MON/USD | 0.00793 | 65.323 | 52.207 | +3.66% | -0.38% | 2.79x | 25.2 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | UNI/USD | 3.7658 | 60.988 | 62.142 | +1.27% | -0.13% | 0.95x | 3.4 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XLM/USD | 0.104437 | 56.314 | 57.343 | +0.67% | -0.17% | 0.98x | 4.7 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | LTC/USD | 34.01 | 55.077 | 59.758 | +1.10% | -0.18% | 0.62x | 5.9 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SEI/USD | 0.0288 | 54.661 | 36.692 | +0.56% | +0.59% | 20.17x | 3.5 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002254 | 52.395 | 60.118 | +2.36% | +0.04% | 0.21x | 13.3 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7131 | 46.835 | 52.615 | +3.47% | +0.11% | 0.37x | 23.9 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | USELESS/USD | 0.07046 | 46.051 | 53.319 | +2.95% | -0.34% | 0.44x | 14.2 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.087631 | 38.722 | 39.722 | +1.48% | -0.20% | 1.00x | 6.3 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | LIGHTER/USD | 2.065 | 37.174 | 34.529 | +0.29% | -0.19% | 1.36x | 19.4 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 34/100 | HIGH 67/100 | Do nothing | WATCH |
| 12 | OP/USD | 0.06203 | 26.553 | 34.453 | +0.31% | -0.93% | 0.67x | 6.4 | 2026-12-05T04:05:02.976696+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 62.142 | 3.7658 | -0.13% | 0.95x |
| 2 | PUMP/USD | 60.118 | 0.002254 | +0.04% | 0.21x |
| 3 | LTC/USD | 59.758 | 34.01 | -0.18% | 0.62x |
| 4 | STABLE/USD | 58.933 | 0.02167 | +2.07% | 1.03x |
| 5 | XLM/USD | 57.343 | 0.104437 | -0.17% | 0.98x |
| 6 | USELESS/USD | 53.319 | 0.07046 | -0.34% | 0.44x |
| 7 | TRUMP/USD | 52.615 | 0.7131 | +0.11% | 0.37x |
| 8 | MON/USD | 52.207 | 0.00793 | -0.38% | 2.79x |
| 9 | CAP/USD | 39.722 | 0.087631 | -0.20% | 1.00x |
| 10 | SEI/USD | 36.692 | 0.0288 | +0.59% | 20.17x |
| 11 | LIGHTER/USD | 34.529 | 2.065 | -0.19% | 1.36x |
| 12 | OP/USD | 34.453 | 0.06203 | -0.93% | 0.67x |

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

- Persisted scans: 3080; predictions: 27959; observations: 1867936.
- Matured sampled outcomes across 1/6/24/48h: 77351; gap abstentions: 30905. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47476200282 · **Generation:** 3080 · **Legacy run:** 47476200282
**Main quote time:** 2026-12-05T04:05:11.430898+00:00 · **Legacy report time:** 2026-12-05T04:05:39.068049+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02167 | 69.60 | +2.07% | 1.03x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 2 | MON/USD | 0.00793 | 65.32 | -0.38% | 2.79x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 3 | UNI/USD | 3.7658 | 60.99 | -0.13% | 0.95x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | XLM/USD | 0.104437 | 56.31 | -0.17% | 0.98x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | LTC/USD | 34.01 | 55.08 | -0.18% | 0.62x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SEI/USD | 0.0288 | 54.66 | +0.59% | 20.17x | STRONG 82/100 | HIGH 60/100 | Watch |
| 7 | PUMP/USD | 0.002254 | 52.39 | +0.04% | 0.21x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | TRUMP/USD | 0.7131 | 46.84 | +0.11% | 0.37x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | USELESS/USD | 0.07046 | 46.05 | -0.34% | 0.44x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | CAP/USD | 0.087631 | 38.72 | -0.20% | 1.00x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | LIGHTER/USD | 2.065 | 37.17 | -0.19% | 1.36x | WEAK 34/100 | HIGH 67/100 | Do nothing |
| 12 | OP/USD | 0.06203 | 26.55 | -0.93% | 0.67x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02161 | 77.78 | +2.07% | 1.03x | 6064 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** STABLE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
