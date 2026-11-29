# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T23:04:18.359330+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46320796339
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d678171afc0b3d7a63025c730f91a3cb8341ef18 (atomic ledger/results publication)
**Ledger generation:** 2365 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05367 | 71.509 | 67.495 | +1.92% | -0.87% | 1.83x | 1.9 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1148 | 70.008 | 72.188 | +7.89% | +1.05% | 0.26x | 8.7 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.68 | 59.338 | 64.929 | +1.53% | +0.49% | 0.20x | 1.6 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 722.18 | 52.058 | 54.822 | +0.41% | +0.61% | 0.42x | 6.1 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.399e-06 | 40.446 | 48.012 | +0.68% | -0.18% | 0.33x | 2.9 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | DCR/USD | 10.361 | 27.980 | 36.072 | +0.88% | -0.06% | 0.22x | 1.9 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | TIA/USD | 0.3272 | 23.751 | 31.400 | +0.40% | -0.24% | 0.36x | 6.1 | 2026-11-29T23:04:09.604882+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.188 | 0.1148 | +1.05% | 0.26x |
| 2 | NIGHT/USD | 67.495 | 0.05367 | -0.87% | 1.83x |
| 3 | HYPE/USD | 64.929 | 63.68 | +0.49% | 0.20x |
| 4 | ZEC/USD | 54.822 | 722.18 | +0.61% | 0.42x |
| 5 | PEPE/USD | 48.012 | 3.399e-06 | -0.18% | 0.33x |
| 6 | DCR/USD | 36.072 | 10.361 | -0.06% | 0.22x |
| 7 | TIA/USD | 31.400 | 0.3272 | -0.24% | 0.36x |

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

- Persisted scans: 2365; predictions: 20770; observations: 1432699.
- Matured sampled outcomes across 1/6/24/48h: 53027; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46320796339 · **Generation:** 2365 · **Legacy run:** 46320796339
**Main quote time:** 2026-11-29T23:04:18.359330+00:00 · **Legacy report time:** 2026-11-29T23:05:22.115700+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05367 | 71.51 | -0.87% | 1.83x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 2 | PONS/USD | 0.1148 | 70.01 | +1.05% | 0.26x | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD | 63.68 | 59.34 | +0.49% | 0.20x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 722.18 | 52.06 | +0.61% | 0.42x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEPE/USD | 3.399e-06 | 40.45 | -0.18% | 0.33x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | DCR/USD | 10.361 | 27.98 | -0.06% | 0.22x | WEAK 19/100 | EXTREME 88/100 | Do nothing |
| 7 | TIA/USD | 0.3272 | 23.75 | -0.24% | 0.36x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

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
