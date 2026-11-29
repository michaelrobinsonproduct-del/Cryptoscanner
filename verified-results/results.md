# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T22:34:00.221670+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46318063702
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 599a38bf455303f9bce4a29b09bb4b89defdc588 (atomic ledger/results publication)
**Ledger generation:** 2362 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.01126 | 81.424 | 68.613 | +11.37% | -0.44% | 4.15x | 17.7 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1146 | 64.711 | 72.152 | +7.71% | -0.09% | 0.30x | 8.8 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | ZRO/USD | 1.111 | 63.056 | 61.626 | +4.81% | -0.27% | 1.28x | 18.0 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.05419 | 62.271 | 70.721 | +2.91% | +0.02% | 0.15x | 9.2 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.6 | 60.965 | 64.035 | +1.40% | +0.16% | 0.61x | 1.6 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LINK/USD | 9.06636 | 59.874 | 44.914 | +0.29% | -0.01% | 5.72x | 4.5 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 725.03 | 58.416 | 59.817 | +0.81% | +0.35% | 0.68x | 1.7 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 182.649 | 48.895 | 55.307 | +0.46% | +0.15% | 0.28x | 5.9 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.412e-06 | 48.450 | 50.827 | +1.07% | +0.38% | 0.57x | 2.9 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DCR/USD | 10.365 | 32.922 | 36.336 | +0.92% | +0.05% | 0.63x | 1.9 | 2026-11-29T22:33:53.293204+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.152 | 0.1146 | -0.09% | 0.30x |
| 2 | NIGHT/USD | 70.721 | 0.05419 | +0.02% | 0.15x |
| 3 | FUN/USD | 68.613 | 0.01126 | -0.44% | 4.15x |
| 4 | HYPE/USD | 64.035 | 63.6 | +0.16% | 0.61x |
| 5 | ZRO/USD | 61.626 | 1.111 | -0.27% | 1.28x |
| 6 | ZEC/USD | 59.817 | 725.03 | +0.35% | 0.68x |
| 7 | TAO/USD | 55.307 | 182.649 | +0.15% | 0.28x |
| 8 | PEPE/USD | 50.827 | 3.412e-06 | +0.38% | 0.57x |
| 9 | LINK/USD | 44.914 | 9.06636 | -0.01% | 5.72x |
| 10 | DCR/USD | 36.336 | 10.365 | +0.05% | 0.63x |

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

- Persisted scans: 2362; predictions: 20753; observations: 1430872.
- Matured sampled outcomes across 1/6/24/48h: 52882; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46318063702 · **Generation:** 2362 · **Legacy run:** 46318063702
**Main quote time:** 2026-11-29T22:34:00.221670+00:00 · **Legacy report time:** 2026-11-29T22:34:51.303836+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.01126 | 81.42 | -0.44% | 4.15x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 2 | PONS/USD | 0.1146 | 64.71 | -0.09% | 0.30x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 3 | ZRO/USD | 1.111 | 63.06 | -0.27% | 1.28x | WEAK 37/100 | HIGH 67/100 | Watch |
| 4 | NIGHT/USD | 0.05419 | 62.27 | +0.02% | 0.15x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 63.6 | 60.96 | +0.16% | 0.61x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | LINK/USD | 9.06636 | 59.87 | -0.01% | 5.72x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 725.03 | 58.42 | +0.35% | 0.68x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 182.649 | 48.90 | +0.15% | 0.28x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.412e-06 | 48.45 | +0.38% | 0.57x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | DCR/USD | 10.365 | 32.92 | +0.05% | 0.63x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59433 | 55.29 | +0.27% | 1.08x | 132366 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
