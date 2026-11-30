# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T11:19:14.452914+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46407470428
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 065290a2014ab4de2649d74cc2ccd23c1071f887 (atomic ledger/results publication)
**Ledger generation:** 2437 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 774.27 | 87.894 | 75.180 | +3.18% | +0.15% | 2.20x | 4.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04943 | 82.054 | 68.266 | +5.51% | -0.24% | 2.56x | 8.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0584473 | 59.207 | 66.761 | +1.76% | -0.04% | 0.26x | 1.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1663.03 | 54.935 | 58.562 | +0.51% | -0.13% | 0.70x | 0.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.9982 | 53.627 | 63.948 | +1.49% | -0.43% | 0.18x | 3.0 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SOL/USD | 71.54 | 52.085 | 56.461 | +0.31% | -0.31% | 0.72x | 1.4 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 66.25 | 51.209 | 58.175 | +0.56% | -0.87% | 0.74x | 1.5 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.123349 | 49.413 | 52.899 | +1.09% | -0.07% | 0.69x | 1.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.94185 | 48.721 | 58.007 | +0.44% | -0.14% | 0.14x | 0.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.6445 | 46.002 | 47.117 | +2.19% | -0.29% | 1.04x | 1.6 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.52e-06 | 43.228 | 51.754 | +1.41% | -0.34% | 0.32x | 2.8 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 6.446 | 38.558 | 45.094 | +0.94% | -0.05% | 0.37x | 3.1 | 2026-11-30T11:19:07.950343+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.180 | 774.27 | +0.15% | 2.20x |
| 2 | SKY/USD | 68.266 | 0.04943 | -0.24% | 2.56x |
| 3 | XDG/USD | 66.761 | 0.0584473 | -0.04% | 0.26x |
| 4 | NEAR/USD | 63.948 | 2.9982 | -0.43% | 0.18x |
| 5 | ETH/USD | 58.562 | 1663.03 | -0.13% | 0.70x |
| 6 | HYPE/USD | 58.175 | 66.25 | -0.87% | 0.74x |
| 7 | XRP/USD | 58.007 | 0.94185 | -0.14% | 0.14x |
| 8 | SOL/USD | 56.461 | 71.54 | -0.31% | 0.72x |
| 9 | XLM/USD | 52.899 | 0.123349 | -0.07% | 0.69x |
| 10 | PEPE/USD | 51.754 | 3.52e-06 | -0.34% | 0.32x |
| 11 | DOT/USD | 47.117 | 0.6445 | -0.29% | 1.04x |
| 12 | AVAX/USD | 45.094 | 6.446 | -0.05% | 0.37x |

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

- Persisted scans: 2437; predictions: 21590; observations: 1476542.
- Matured sampled outcomes across 1/6/24/48h: 55712; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46407470428 · **Generation:** 2437 · **Legacy run:** 46407470428
**Main quote time:** 2026-11-30T11:19:14.452914+00:00 · **Legacy report time:** 2026-11-30T11:20:10.676597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 774.27 | 87.89 | +0.15% | 2.20x | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | SKY/USD | 0.04943 | 82.05 | -0.24% | 2.56x | STRONG 71/100 | HIGH 66/100 | Watch |
| 3 | XDG/USD | 0.0584473 | 59.21 | -0.04% | 0.26x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1663.03 | 54.94 | -0.13% | 0.70x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | NEAR/USD | 2.9982 | 53.63 | -0.43% | 0.18x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SOL/USD | 71.54 | 52.08 | -0.31% | 0.72x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 66.25 | 51.21 | -0.87% | 0.74x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XLM/USD ⭐ | 0.123349 | 49.41 | -0.07% | 0.69x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.94185 | 48.72 | -0.14% | 0.14x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | DOT/USD ⭐ | 0.6445 | 46.00 | -0.29% | 1.04x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 11 | PEPE/USD | 3.52e-06 | 43.23 | -0.34% | 0.32x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 6.446 | 38.56 | -0.05% | 0.37x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 773.75 | 88.12 | +0.27% | 2.70x | 24746 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.6444 | 62.49 | +0.14% | 1.14x | 8227 | MODERATE 66/100 | HIGH 67/100 | Watch |
| 3 | XLM/USD ⭐ | 0.123349 | 54.09 | +0.12% | 1.12x | 8106 | MODERATE 62/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, XLM/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
