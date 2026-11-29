# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T23:23:49.323730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46322693706
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 96b9827f8f441bd7423ed03af27ac01a1503b7b3 (atomic ledger/results publication)
**Ledger generation:** 2367 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1141 | 76.402 | 72.174 | +7.24% | -0.35% | 1.60x | 8.8 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05345 | 75.552 | 62.694 | +1.50% | -0.43% | 3.63x | 5.6 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.54 | 68.467 | 62.578 | +1.31% | +0.02% | 1.58x | 3.1 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FUN/USD | 0.01127 | 67.764 | 73.029 | +11.47% | +0.00% | 0.47x | 8.9 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | ZEC/USD | 722.83 | 62.254 | 56.357 | +0.50% | +0.23% | 1.48x | 4.3 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XAUT/USD | 3667.9 | 53.091 | 35.444 | +0.49% | +0.53% | 7.82x | 0.3 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.402e-06 | 50.302 | 47.270 | +0.77% | +0.41% | 1.10x | 5.9 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002592 | 38.366 | 46.805 | +2.09% | -0.31% | 0.31x | 7.7 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | DCR/USD | 10.358 | 34.962 | 35.870 | +0.85% | -0.03% | 0.92x | 1.9 | 2026-11-29T23:23:40.495133+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 73.029 | 0.01127 | +0.00% | 0.47x |
| 2 | PONS/USD | 72.174 | 0.1141 | -0.35% | 1.60x |
| 3 | NIGHT/USD | 62.694 | 0.05345 | -0.43% | 3.63x |
| 4 | HYPE/USD | 62.578 | 63.54 | +0.02% | 1.58x |
| 5 | ZEC/USD | 56.357 | 722.83 | +0.23% | 1.48x |
| 6 | PEPE/USD | 47.270 | 3.402e-06 | +0.41% | 1.10x |
| 7 | PUMP/USD | 46.805 | 0.002592 | -0.31% | 0.31x |
| 8 | DCR/USD | 35.870 | 10.358 | -0.03% | 0.92x |
| 9 | XAUT/USD | 35.444 | 3667.9 | +0.53% | 7.82x |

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

- Persisted scans: 2367; predictions: 20786; observations: 1433917.
- Matured sampled outcomes across 1/6/24/48h: 53098; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46322693706 · **Generation:** 2367 · **Legacy run:** 46322693706
**Main quote time:** 2026-11-29T23:23:49.323730+00:00 · **Legacy report time:** 2026-11-29T23:24:31.937950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1141 | 76.40 | -0.35% | 1.60x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 2 | NIGHT/USD | 0.05345 | 75.55 | -0.43% | 3.63x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 63.54 | 68.47 | +0.02% | 1.58x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 4 | FUN/USD | 0.01127 | 67.76 | +0.00% | 0.47x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 5 | ZEC/USD ⭐ | 722.83 | 62.25 | +0.23% | 1.48x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | XAUT/USD | 3667.9 | 53.09 | +0.53% | 7.82x | STRONG 82/100 | HIGH 60/100 | Watch |
| 7 | PEPE/USD | 3.402e-06 | 50.30 | +0.41% | 1.10x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | PUMP/USD | 0.002592 | 38.37 | -0.31% | 0.31x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | DCR/USD | 10.358 | 34.96 | -0.03% | 0.92x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 722.27 | 53.84 | +0.23% | 1.48x | 21842 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
