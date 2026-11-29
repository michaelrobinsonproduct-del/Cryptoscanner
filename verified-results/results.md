# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T19:09:13.295432+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46298802859
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 32326cc1008e5a87823ce079791b784c4d1568b2 (atomic ledger/results publication)
**Ledger generation:** 2341 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 757.42 | 92.765 | 90.387 | +5.31% | +0.71% | 0.88x | 3.6 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002717 | 91.880 | 76.326 | +7.01% | +0.11% | 2.59x | 7.4 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Watch | WATCH |
| 3 | HYPE/USD | 66.15 | 87.327 | 92.525 | +5.47% | -0.14% | 0.55x | 1.5 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZRO/USD | 1.139 | 84.867 | 72.473 | +7.45% | -0.52% | 4.19x | 17.6 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.524e-06 | 76.845 | 73.203 | +4.38% | -0.06% | 1.39x | 5.7 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.05477 | 73.696 | 80.308 | +4.01% | +0.07% | 0.30x | 5.5 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 72.52 | 71.422 | 74.572 | +2.89% | -0.06% | 0.71x | 1.4 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PONS/USD | 0.117 | 70.875 | 71.668 | +9.96% | +0.35% | 0.75x | 8.6 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | DRV/USD | 0.37194 | 65.075 | 68.337 | +7.54% | +0.01% | 0.67x | 19.4 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | TAO/USD | 187.2223 | 64.102 | 71.013 | +2.98% | +0.19% | 0.21x | 7.0 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 60552.8 | 63.252 | 69.501 | +2.07% | -0.01% | 0.38x | 0.0 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1669.62 | 57.945 | 64.989 | +1.43% | -0.00% | 0.30x | 0.1 | 2026-11-29T19:09:04.599835+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 92.525 | 66.15 | -0.14% | 0.55x |
| 2 | ZEC/USD | 90.387 | 757.42 | +0.71% | 0.88x |
| 3 | NIGHT/USD | 80.308 | 0.05477 | +0.07% | 0.30x |
| 4 | PUMP/USD | 76.326 | 0.002717 | +0.11% | 2.59x |
| 5 | SOL/USD | 74.572 | 72.52 | -0.06% | 0.71x |
| 6 | PEPE/USD | 73.203 | 3.524e-06 | -0.06% | 1.39x |
| 7 | ZRO/USD | 72.473 | 1.139 | -0.52% | 4.19x |
| 8 | PONS/USD | 71.668 | 0.117 | +0.35% | 0.75x |
| 9 | TAO/USD | 71.013 | 187.2223 | +0.19% | 0.21x |
| 10 | XBT/USD | 69.501 | 60552.8 | -0.01% | 0.38x |
| 11 | DRV/USD | 68.337 | 0.37194 | +0.01% | 0.67x |
| 12 | ETH/USD | 64.989 | 1669.62 | -0.00% | 0.30x |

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

- Persisted scans: 2341; predictions: 20505; observations: 1418083.
- Matured sampled outcomes across 1/6/24/48h: 52007; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 169 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46298802859 · **Generation:** 2341 · **Legacy run:** 46298802859
**Main quote time:** 2026-11-29T19:09:13.295432+00:00 · **Legacy report time:** 2026-11-29T19:10:13.899111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 757.42 | 92.77 | +0.71% | 0.88x | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002717 | 91.88 | +0.11% | 2.59x | STRONG 100/100 | HIGH 60/100 | Watch |
| 3 | HYPE/USD | 66.15 | 87.33 | -0.14% | 0.55x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZRO/USD | 1.139 | 84.87 | -0.52% | 4.19x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 5 | PEPE/USD | 3.524e-06 | 76.84 | -0.06% | 1.39x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.05477 | 73.70 | +0.07% | 0.30x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 72.52 | 71.42 | -0.06% | 0.71x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | PONS/USD | 0.117 | 70.88 | +0.35% | 0.75x | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |
| 9 | DRV/USD ⭐ | 0.37194 | 65.07 | +0.01% | 0.67x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 10 | TAO/USD | 187.2223 | 64.10 | +0.19% | 0.21x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 60552.8 | 63.25 | -0.01% | 0.38x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1669.62 | 57.95 | -0.00% | 0.30x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 758.45 | 100.00 | +1.15% | 1.04x | 19756 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002718 | 81.89 | +0.26% | 2.96x | 3136 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | DRV/USD ⭐ | 0.37238 | 74.07 | +0.23% | 1.39x | 3177 | STRONG 87/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ZEC/USD, PUMP/USD, DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
