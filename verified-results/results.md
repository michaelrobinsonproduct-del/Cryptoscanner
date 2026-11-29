# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T14:19:42.488347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46271736506
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b2db1238c5087ce024b24c35edeb530fea26360e (atomic ledger/results publication)
**Ledger generation:** 2311 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.726 | 87.426 | 72.243 | +6.78% | +0.04% | 2.64x | 11.0 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 2 | OP/USD | 0.0715 | 66.373 | 61.221 | +4.84% | +1.27% | 0.88x | 14.0 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | FUN/USD | 0.01064 | 65.628 | 63.291 | +5.24% | +0.57% | 0.95x | 9.4 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.05358 | 61.214 | 66.297 | +1.75% | -0.52% | 0.75x | 1.9 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 71.51 | 58.114 | 64.531 | +1.46% | -0.07% | 0.39x | 1.4 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | 2Z/USD | 0.01618 | 57.977 | 48.642 | +2.99% | +0.93% | 1.47x | 6.2 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.59 | 54.936 | 63.137 | +1.39% | +0.02% | 0.17x | 3.1 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 9.27507 | 53.332 | 60.150 | +2.60% | +0.07% | 0.28x | 6.8 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 59592.5 | 51.146 | 58.169 | +0.45% | -0.15% | 0.37x | 0.0 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 723.84 | 50.415 | 57.967 | +0.64% | -0.17% | 0.33x | 3.0 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1651.37 | 49.842 | 57.228 | +0.32% | -0.08% | 0.30x | 0.1 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.468e-06 | 49.559 | 61.291 | +2.73% | -0.46% | 0.06x | 5.8 | 2026-11-29T14:19:33.668970+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LIGHTER/USD | 72.243 | 2.726 | +0.04% | 2.64x |
| 2 | NIGHT/USD | 66.297 | 0.05358 | -0.52% | 0.75x |
| 3 | SOL/USD | 64.531 | 71.51 | -0.07% | 0.39x |
| 4 | FUN/USD | 63.291 | 0.01064 | +0.57% | 0.95x |
| 5 | HYPE/USD | 63.137 | 63.59 | +0.02% | 0.17x |
| 6 | PEPE/USD | 61.291 | 3.468e-06 | -0.46% | 0.06x |
| 7 | OP/USD | 61.221 | 0.0715 | +1.27% | 0.88x |
| 8 | LINK/USD | 60.150 | 9.27507 | +0.07% | 0.28x |
| 9 | XBT/USD | 58.169 | 59592.5 | -0.15% | 0.37x |
| 10 | ZEC/USD | 57.967 | 723.84 | -0.17% | 0.33x |
| 11 | ETH/USD | 57.228 | 1651.37 | -0.08% | 0.30x |
| 12 | 2Z/USD | 48.642 | 0.01618 | +0.93% | 1.47x |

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

- Persisted scans: 2311; predictions: 20145; observations: 1399813.
- Matured sampled outcomes across 1/6/24/48h: 51080; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46271736506 · **Generation:** 2311 · **Legacy run:** 46271736506
**Main quote time:** 2026-11-29T14:19:42.488347+00:00 · **Legacy report time:** 2026-11-29T14:20:33.184627+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD | 2.726 | 87.43 | +0.04% | 2.64x | STRONG 84/100 | HIGH 66/100 | Watch |
| 2 | OP/USD | 0.0715 | 66.37 | +1.27% | 0.88x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 3 | FUN/USD | 0.01064 | 65.63 | +0.57% | 0.95x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 4 | NIGHT/USD | 0.05358 | 61.21 | -0.52% | 0.75x | WEAK 36/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 71.51 | 58.11 | -0.07% | 0.39x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | 2Z/USD ⭐ | 0.01618 | 57.98 | +0.93% | 1.47x | STRONG 84/100 | HIGH 67/100 | Watch |
| 7 | HYPE/USD | 63.59 | 54.94 | +0.02% | 0.17x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 9.27507 | 53.33 | +0.07% | 0.28x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 59592.5 | 51.15 | -0.15% | 0.37x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ZEC/USD | 723.84 | 50.42 | -0.17% | 0.33x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1651.37 | 49.84 | -0.08% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.468e-06 | 49.56 | -0.46% | 0.06x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01632 | 59.45 | +0.50% | 1.37x | 1131 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** 2Z/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
