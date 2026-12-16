# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T10:02:20.706802+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49768970449
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0f43a1e01c15ddce37df4a2b6ed8e58760a6eecd (atomic ledger/results publication)
**Ledger generation:** 4368 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 354.9 | 76.784 | 65.920 | +1.60% | -0.10% | 2.14x | 0.6 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8166 | 73.078 | 73.051 | +7.73% | +0.01% | 1.00x | 12.2 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.34 | 67.979 | 68.205 | +2.11% | -0.28% | 1.12x | 3.2 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 4 | VVV/USD | 23.969 | 64.222 | 73.930 | +4.13% | -0.05% | 0.06x | 8.4 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5415 | 57.817 | 46.318 | +1.48% | -0.20% | 2.25x | 1.8 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 41.18 | 56.185 | 62.399 | +1.40% | -0.98% | 0.87x | 4.9 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | SOL/USD | 55.15 | 50.416 | 58.307 | +0.60% | -0.16% | 0.29x | 1.8 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.281302 | 44.490 | 46.712 | +0.92% | -0.01% | 0.78x | 0.8 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07449 | 44.108 | 51.163 | +2.21% | -0.01% | 0.30x | 5.4 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.587 | 43.409 | 47.945 | +1.77% | -0.07% | 0.58x | 5.4 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.502e-06 | 40.545 | 49.630 | +1.30% | -0.29% | 0.23x | 5.7 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.119837 | 36.649 | 44.476 | +0.32% | -0.33% | 0.38x | 0.1 | 2026-12-16T10:02:11.914609+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.930 | 23.969 | -0.05% | 0.06x |
| 2 | TRUMP/USD | 73.051 | 0.8166 | +0.01% | 1.00x |
| 3 | HYPE/USD | 68.205 | 63.34 | -0.28% | 1.12x |
| 4 | XMR/USD | 65.920 | 354.9 | -0.10% | 2.14x |
| 5 | LTC/USD | 62.399 | 41.18 | -0.98% | 0.87x |
| 6 | SOL/USD | 58.307 | 55.15 | -0.16% | 0.29x |
| 7 | CC/USD | 51.163 | 0.07449 | -0.01% | 0.30x |
| 8 | PEPE/USD | 49.630 | 3.502e-06 | -0.29% | 0.23x |
| 9 | AVAX/USD | 47.945 | 5.587 | -0.07% | 0.58x |
| 10 | TRX/USD | 46.712 | 0.281302 | -0.01% | 0.78x |
| 11 | DOT/USD | 46.318 | 0.5415 | -0.20% | 2.25x |
| 12 | ADA/USD | 44.476 | 0.119837 | -0.33% | 0.38x |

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

- Persisted scans: 4368; predictions: 42310; observations: 2640829.
- Matured sampled outcomes across 1/6/24/48h: 124289; gap abstentions: 39638. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49768970449 · **Generation:** 4368 · **Legacy run:** 49768970449
**Main quote time:** 2026-12-16T10:02:20.706802+00:00 · **Legacy report time:** 2026-12-16T10:02:52.620020+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 354.9 | 76.78 | -0.10% | 2.14x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD | 0.8166 | 73.08 | +0.01% | 1.00x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 3 | HYPE/USD | 63.34 | 67.98 | -0.28% | 1.12x | WEAK 44/100 | HIGH 68/100 | Watch |
| 4 | VVV/USD | 23.969 | 64.22 | -0.05% | 0.06x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | DOT/USD | 0.5415 | 57.82 | -0.20% | 2.25x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 41.18 | 56.19 | -0.98% | 0.87x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | SOL/USD | 55.15 | 50.42 | -0.16% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.281302 | 44.49 | -0.01% | 0.78x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 9 | CC/USD | 0.07449 | 44.11 | -0.01% | 0.30x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AVAX/USD | 5.587 | 43.41 | -0.07% | 0.58x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEPE/USD | 3.502e-06 | 40.55 | -0.29% | 0.23x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.119837 | 36.65 | -0.33% | 0.38x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1412 | 58.95 | +0.14% | 1.17x | 5387 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
