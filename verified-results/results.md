# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T11:09:34.982640+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46405881427
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 822897058a4963a8ed3cfaaad3fd23fd34c31e76 (atomic ledger/results publication)
**Ledger generation:** 2436 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 770.1 | 90.764 | 72.254 | +2.62% | +0.70% | 5.38x | 2.2 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04973 | 77.905 | 71.757 | +6.15% | +0.59% | 1.32x | 10.1 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 3 | SHIB/USD | 3.682e-06 | 65.270 | 48.773 | +2.59% | +0.30% | 3.51x | 5.4 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0583199 | 55.982 | 65.551 | +1.54% | +0.02% | 0.03x | 0.4 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.994 | 54.760 | 62.785 | +1.35% | +0.10% | 0.15x | 3.3 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1664.91 | 54.442 | 59.357 | +0.63% | +0.12% | 0.45x | 0.1 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 71.58 | 53.849 | 56.853 | +0.36% | -0.07% | 0.73x | 1.4 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | AVAX/USD | 6.43 | 51.599 | 44.067 | +0.69% | -0.02% | 1.76x | 1.6 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 66.08 | 50.157 | 55.612 | +0.30% | +0.29% | 0.31x | 3.0 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.123271 | 48.558 | 52.954 | +1.03% | -0.05% | 0.59x | 0.1 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.94119 | 48.536 | 57.515 | +0.37% | -0.04% | 0.12x | 0.1 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.144553 | 46.091 | 45.052 | +0.29% | +0.27% | 0.97x | 4.6 | 2026-11-30T11:09:28.808765+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 72.254 | 770.1 | +0.70% | 5.38x |
| 2 | SKY/USD | 71.757 | 0.04973 | +0.59% | 1.32x |
| 3 | XDG/USD | 65.551 | 0.0583199 | +0.02% | 0.03x |
| 4 | NEAR/USD | 62.785 | 2.994 | +0.10% | 0.15x |
| 5 | ETH/USD | 59.357 | 1664.91 | +0.12% | 0.45x |
| 6 | XRP/USD | 57.515 | 0.94119 | -0.04% | 0.12x |
| 7 | SOL/USD | 56.853 | 71.58 | -0.07% | 0.73x |
| 8 | HYPE/USD | 55.612 | 66.08 | +0.29% | 0.31x |
| 9 | XLM/USD | 52.954 | 0.123271 | -0.05% | 0.59x |
| 10 | SHIB/USD | 48.773 | 3.682e-06 | +0.30% | 3.51x |
| 11 | ADA/USD | 45.052 | 0.144553 | +0.27% | 0.97x |
| 12 | AVAX/USD | 44.067 | 6.43 | -0.02% | 1.76x |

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

- Persisted scans: 2436; predictions: 21578; observations: 1475934.
- Matured sampled outcomes across 1/6/24/48h: 55679; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46405881427 · **Generation:** 2436 · **Legacy run:** 46405881427
**Main quote time:** 2026-11-30T11:09:34.982640+00:00 · **Legacy report time:** 2026-11-30T11:10:39.019161+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 770.1 | 90.76 | +0.70% | 5.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD | 0.04973 | 77.91 | +0.59% | 1.32x | STRONG 79/100 | HIGH 66/100 | Watch |
| 3 | SHIB/USD | 3.682e-06 | 65.27 | +0.30% | 3.51x | STRONG 88/100 | HIGH 60/100 | Watch |
| 4 | XDG/USD | 0.0583199 | 55.98 | +0.02% | 0.03x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.994 | 54.76 | +0.10% | 0.15x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1664.91 | 54.44 | +0.12% | 0.45x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 71.58 | 53.85 | -0.07% | 0.73x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | AVAX/USD | 6.43 | 51.60 | -0.02% | 1.76x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 66.08 | 50.16 | +0.29% | 0.31x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.123271 | 48.56 | -0.05% | 0.59x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.94119 | 48.54 | -0.04% | 0.12x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.144553 | 46.09 | +0.27% | 0.97x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.05152 | 59.60 | +0.16% | 1.71x | 1581 | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
