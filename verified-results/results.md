# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T20:29:14.786762+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46306339141
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4ad313bea10dd1100c07e66a54cebfc6df420fec (atomic ledger/results publication)
**Ledger generation:** 2349 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZRO/USD | 1.137 | 86.581 | 72.462 | +7.26% | -0.18% | 3.90x | 17.6 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002679 | 79.835 | 70.391 | +5.51% | -1.11% | 2.55x | 7.5 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.1 | 77.836 | 80.795 | +3.79% | -0.75% | 1.08x | 1.5 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.05466 | 77.297 | 77.929 | +3.80% | -0.45% | 1.16x | 7.3 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ZEC/USD | 747.54 | 73.053 | 81.216 | +3.94% | -1.12% | 0.74x | 2.7 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.506e-06 | 70.480 | 70.440 | +3.85% | -0.51% | 1.26x | 2.9 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 72.05 | 65.454 | 69.899 | +2.23% | -0.22% | 0.67x | 1.4 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TAO/USD | 186.2325 | 64.894 | 67.394 | +2.43% | -0.38% | 0.94x | 7.3 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 60263.5 | 63.135 | 66.087 | +1.58% | -0.23% | 0.82x | 0.0 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.05073 | 63.060 | 70.965 | +8.37% | -0.14% | 0.28x | 9.9 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1664.23 | 61.521 | 62.697 | +1.10% | -0.15% | 0.96x | 0.1 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0579037 | 60.991 | 64.639 | +2.11% | -0.25% | 0.76x | 0.8 | 2026-11-29T20:29:07.893925+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.216 | 747.54 | -1.12% | 0.74x |
| 2 | HYPE/USD | 80.795 | 65.1 | -0.75% | 1.08x |
| 3 | NIGHT/USD | 77.929 | 0.05466 | -0.45% | 1.16x |
| 4 | ZRO/USD | 72.462 | 1.137 | -0.18% | 3.90x |
| 5 | TRUST/USD | 70.965 | 0.05073 | -0.14% | 0.28x |
| 6 | PEPE/USD | 70.440 | 3.506e-06 | -0.51% | 1.26x |
| 7 | PUMP/USD | 70.391 | 0.002679 | -1.11% | 2.55x |
| 8 | SOL/USD | 69.899 | 72.05 | -0.22% | 0.67x |
| 9 | TAO/USD | 67.394 | 186.2325 | -0.38% | 0.94x |
| 10 | XBT/USD | 66.087 | 60263.5 | -0.23% | 0.82x |
| 11 | XDG/USD | 64.639 | 0.0579037 | -0.25% | 0.76x |
| 12 | ETH/USD | 62.697 | 1664.23 | -0.15% | 0.96x |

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

- Persisted scans: 2349; predictions: 20601; observations: 1422955.
- Matured sampled outcomes across 1/6/24/48h: 52323; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46306339141 · **Generation:** 2349 · **Legacy run:** 46306339141
**Main quote time:** 2026-11-29T20:29:14.786762+00:00 · **Legacy report time:** 2026-11-29T20:30:09.137987+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZRO/USD | 1.137 | 86.58 | -0.18% | 3.90x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 2 | PUMP/USD | 0.002679 | 79.83 | -1.11% | 2.55x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 65.1 | 77.84 | -0.75% | 1.08x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.05466 | 77.30 | -0.45% | 1.16x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | ZEC/USD | 747.54 | 73.05 | -1.12% | 0.74x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 6 | PEPE/USD | 3.506e-06 | 70.48 | -0.51% | 1.26x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 72.05 | 65.45 | -0.22% | 0.67x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | TAO/USD | 186.2325 | 64.89 | -0.38% | 0.94x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 60263.5 | 63.14 | -0.23% | 0.82x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | TRUST/USD | 0.05073 | 63.06 | -0.14% | 0.28x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 11 | ETH/USD | 1664.23 | 61.52 | -0.15% | 0.96x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.0579037 | 60.99 | -0.25% | 0.76x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TIA/USD | 0.3364 | 76.68 | +0.06% | 5.97x | 2377 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
