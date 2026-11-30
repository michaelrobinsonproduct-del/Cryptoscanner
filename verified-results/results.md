# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:29:28.616009+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46346883063
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 09890c6c618759902d55bd2938a2b3676da680ba (atomic ledger/results publication)
**Ledger generation:** 2391 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.02 | 88.630 | 65.621 | +1.73% | +1.60% | 6.81x | 3.0 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 768.18 | 70.777 | 69.158 | +2.37% | +0.65% | 0.84x | 4.8 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1668.57 | 66.070 | 60.157 | +0.85% | -0.01% | 1.59x | 1.6 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9827 | 62.106 | 59.932 | +0.97% | +0.52% | 0.96x | 3.7 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZAMA/USD | 0.05459 | 60.435 | 65.348 | +5.26% | -0.04% | 0.53x | 5.5 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | XBT/USD | 60276.4 | 56.903 | 58.756 | +0.54% | +0.04% | 0.79x | 0.0 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 71.81 | 56.642 | 59.113 | +0.69% | +0.07% | 0.72x | 1.4 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0577103 | 52.886 | 56.531 | +0.48% | +0.12% | 0.58x | 0.5 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 186.1233 | 51.836 | 56.105 | +0.47% | +0.30% | 0.42x | 4.4 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.122613 | 51.313 | 49.561 | +0.49% | +0.23% | 1.06x | 1.3 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.546e-06 | 50.371 | 58.784 | +2.16% | +0.14% | 0.09x | 5.6 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.94152 | 49.550 | 57.761 | +0.40% | +0.12% | 0.12x | 0.1 | 2026-11-30T03:29:22.429167+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.158 | 768.18 | +0.65% | 0.84x |
| 2 | HYPE/USD | 65.621 | 67.02 | +1.60% | 6.81x |
| 3 | ZAMA/USD | 65.348 | 0.05459 | -0.04% | 0.53x |
| 4 | ETH/USD | 60.157 | 1668.57 | -0.01% | 1.59x |
| 5 | NEAR/USD | 59.932 | 2.9827 | +0.52% | 0.96x |
| 6 | SOL/USD | 59.113 | 71.81 | +0.07% | 0.72x |
| 7 | PEPE/USD | 58.784 | 3.546e-06 | +0.14% | 0.09x |
| 8 | XBT/USD | 58.756 | 60276.4 | +0.04% | 0.79x |
| 9 | XRP/USD | 57.761 | 0.94152 | +0.12% | 0.12x |
| 10 | XDG/USD | 56.531 | 0.0577103 | +0.12% | 0.58x |
| 11 | TAO/USD | 56.105 | 186.1233 | +0.30% | 0.42x |
| 12 | XLM/USD | 49.561 | 0.122613 | +0.23% | 1.06x |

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

- Persisted scans: 2391; predictions: 21041; observations: 1448533.
- Matured sampled outcomes across 1/6/24/48h: 54038; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46346883063 · **Generation:** 2391 · **Legacy run:** 46346883063
**Main quote time:** 2026-11-30T03:29:28.616009+00:00 · **Legacy report time:** 2026-11-30T03:30:37.625737+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.02 | 88.63 | +1.60% | 6.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 768.18 | 70.78 | +0.65% | 0.84x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1668.57 | 66.07 | -0.01% | 1.59x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.9827 | 62.11 | +0.52% | 0.96x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | ZAMA/USD | 0.05459 | 60.43 | -0.04% | 0.53x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 6 | XBT/USD | 60276.4 | 56.90 | +0.04% | 0.79x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 71.81 | 56.64 | +0.07% | 0.72x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0577103 | 52.89 | +0.12% | 0.58x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 186.1233 | 51.84 | +0.30% | 0.42x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.122613 | 51.31 | +0.23% | 1.06x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.546e-06 | 50.37 | +0.14% | 0.09x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.94152 | 49.55 | +0.12% | 0.12x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67 | 72.63 | +0.19% | 2.40x | 22440 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
