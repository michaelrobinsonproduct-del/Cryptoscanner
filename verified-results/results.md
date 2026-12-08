# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T22:29:42.830959+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48176041126
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fd62181869875c8c1343f93bc36abf05f28ebed1 (atomic ledger/results publication)
**Ledger generation:** 3461 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 346.61 | 88.988 | 95.530 | +9.74% | +0.17% | 0.26x | 8.9 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.2993 | 83.130 | 73.437 | +8.64% | +0.91% | 1.51x | 10.0 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.943 | 74.570 | 57.493 | +0.53% | +0.42% | 2.95x | 2.4 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 764.85 | 71.094 | 77.037 | +3.41% | -0.04% | 0.42x | 3.7 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XTEN/USD | 0.1291 | 68.454 | 65.439 | +10.72% | -2.40% | 5.10x | 23.2 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | AVAX/USD | 5.688 | 66.252 | 51.603 | +2.17% | -0.07% | 4.95x | 5.3 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 59.31 | 65.226 | 71.853 | +2.65% | -0.13% | 0.40x | 3.4 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.702e-06 | 60.114 | 65.985 | +3.12% | -0.08% | 0.45x | 5.4 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79042 | 57.244 | 58.157 | +0.46% | -0.03% | 0.92x | 0.1 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SOL/USD | 59.68 | 56.609 | 61.032 | +0.98% | -0.18% | 0.65x | 1.7 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LTC/USD | 35.21 | 54.502 | 57.176 | +0.51% | -0.09% | 0.78x | 2.8 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | QNT/USD | 119.75 | 49.913 | 45.614 | +1.17% | -0.06% | 1.46x | 3.3 | 2026-12-08T22:29:35.083975+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.530 | 346.61 | +0.17% | 0.26x |
| 2 | ZEC/USD | 77.037 | 764.85 | -0.04% | 0.42x |
| 3 | ANTS/USD | 73.437 | 0.2993 | +0.91% | 1.51x |
| 4 | HYPE/USD | 71.853 | 59.31 | -0.13% | 0.40x |
| 5 | PEPE/USD | 65.985 | 3.702e-06 | -0.08% | 0.45x |
| 6 | XTEN/USD | 65.439 | 0.1291 | -2.40% | 5.10x |
| 7 | SOL/USD | 61.032 | 59.68 | -0.18% | 0.65x |
| 8 | XRP/USD | 58.157 | 0.79042 | -0.03% | 0.92x |
| 9 | NEAR/USD | 57.493 | 2.943 | +0.42% | 2.95x |
| 10 | LTC/USD | 57.176 | 35.21 | -0.09% | 0.78x |
| 11 | AVAX/USD | 51.603 | 5.688 | -0.07% | 4.95x |
| 12 | QNT/USD | 45.614 | 119.75 | -0.06% | 1.46x |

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

- Persisted scans: 3461; predictions: 32447; observations: 2098513.
- Matured sampled outcomes across 1/6/24/48h: 92011; gap abstentions: 35022. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48176041126 · **Generation:** 3461 · **Legacy run:** 48176041126
**Main quote time:** 2026-12-08T22:29:42.830959+00:00 · **Legacy report time:** 2026-12-08T22:30:12.452304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 346.61 | 88.99 | +0.17% | 0.26x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 2 | ANTS/USD | 0.2993 | 83.13 | +0.91% | 1.51x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 3 | NEAR/USD | 2.943 | 74.57 | +0.42% | 2.95x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 764.85 | 71.09 | -0.04% | 0.42x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | XTEN/USD | 0.1291 | 68.45 | -2.40% | 5.10x | MODERATE 54/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | AVAX/USD | 5.688 | 66.25 | -0.07% | 4.95x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 59.31 | 65.23 | -0.13% | 0.40x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEPE/USD | 3.702e-06 | 60.11 | -0.08% | 0.45x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.79042 | 57.24 | -0.03% | 0.92x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | SOL/USD | 59.68 | 56.61 | -0.18% | 0.65x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LTC/USD | 35.21 | 54.50 | -0.09% | 0.78x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 12 | QNT/USD | 119.75 | 49.91 | -0.06% | 1.46x | MODERATE 45/100 | HIGH 61/100 | Watch |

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
