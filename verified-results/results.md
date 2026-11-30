# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T21:31:27.525075+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46517288461
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ae3304d4f987aa268b34ec007e2ee4812f510082 (atomic ledger/results publication)
**Ledger generation:** 2496 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0578797 | 71.888 | 58.426 | +0.77% | -0.31% | 2.54x | 0.5 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 774.72 | 69.540 | 75.279 | +3.24% | -0.78% | 0.82x | 4.8 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | AAVE/USD | 93.65 | 60.602 | 49.418 | +2.23% | -0.41% | 2.33x | 5.3 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.483e-06 | 53.782 | 40.642 | +0.35% | -0.37% | 3.93x | 5.7 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BAT/USD | 0.07406 | 45.771 | 32.520 | +0.72% | -0.35% | 4.01x | 6.8 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.965 | 45.370 | 55.897 | +0.37% | -0.67% | 0.28x | 3.4 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.6415 | 39.197 | 43.792 | +1.71% | -0.37% | 0.73x | 3.1 | 2026-11-30T21:31:21.058555+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.279 | 774.72 | -0.78% | 0.82x |
| 2 | XDG/USD | 58.426 | 0.0578797 | -0.31% | 2.54x |
| 3 | NEAR/USD | 55.897 | 2.965 | -0.67% | 0.28x |
| 4 | AAVE/USD | 49.418 | 93.65 | -0.41% | 2.33x |
| 5 | DOT/USD | 43.792 | 0.6415 | -0.37% | 0.73x |
| 6 | PEPE/USD | 40.642 | 3.483e-06 | -0.37% | 3.93x |
| 7 | BAT/USD | 32.520 | 0.07406 | -0.35% | 4.01x |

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

- Persisted scans: 2496; predictions: 22251; observations: 1512508.
- Matured sampled outcomes across 1/6/24/48h: 58088; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46517288461 · **Generation:** 2496 · **Legacy run:** 46517288461
**Main quote time:** 2026-11-30T21:31:27.525075+00:00 · **Legacy report time:** 2026-11-30T21:32:33.590467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0578797 | 71.89 | -0.31% | 2.54x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 774.72 | 69.54 | -0.78% | 0.82x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | AAVE/USD | 93.65 | 60.60 | -0.41% | 2.33x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 4 | PEPE/USD | 3.483e-06 | 53.78 | -0.37% | 3.93x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | BAT/USD | 0.07406 | 45.77 | -0.35% | 4.01x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 6 | NEAR/USD | 2.965 | 45.37 | -0.67% | 0.28x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DOT/USD | 0.6415 | 39.20 | -0.37% | 0.73x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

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
