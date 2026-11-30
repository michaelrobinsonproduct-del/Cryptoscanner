# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T18:24:49.283648+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46483041719
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 53da466df2cf606c6f932b27310b6c56bb9e0375 (atomic ledger/results publication)
**Ledger generation:** 2478 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 772.7 | 74.204 | 73.256 | +2.97% | +1.27% | 0.46x | 5.1 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9735 | 73.435 | 58.083 | +0.66% | +0.07% | 3.43x | 3.0 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04926 | 67.499 | 66.896 | +5.14% | -0.04% | 1.08x | 10.2 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7468 | 61.908 | 66.062 | +5.33% | +0.32% | 0.42x | 13.4 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.48e-06 | 59.727 | 42.683 | +0.26% | +0.63% | 2.39x | 2.9 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | 2Z/USD | 0.01733 | 59.689 | 62.309 | +10.52% | +0.93% | 0.27x | 28.8 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0578926 | 54.957 | 59.932 | +0.79% | -0.10% | 0.55x | 0.7 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.6426 | 44.169 | 45.301 | +1.89% | +0.31% | 0.73x | 1.6 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | AVAX/USD | 6.407 | 36.950 | 44.613 | +0.33% | +0.14% | 0.16x | 4.7 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CAP/USD | 0.092999 | 31.113 | 43.125 | +1.90% | -1.10% | 0.35x | 5.1 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | WEAK 21/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07454 | 25.537 | 33.482 | +0.26% | +0.01% | 0.20x | 5.4 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 12 | BAT/USD | 0.07384 | 22.991 | 31.113 | +0.42% | +0.08% | 0.15x | 5.4 | 2026-11-30T18:24:40.391279+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 73.256 | 772.7 | +1.27% | 0.46x |
| 2 | SKY/USD | 66.896 | 0.04926 | -0.04% | 1.08x |
| 3 | TRUMP/USD | 66.062 | 0.7468 | +0.32% | 0.42x |
| 4 | 2Z/USD | 62.309 | 0.01733 | +0.93% | 0.27x |
| 5 | XDG/USD | 59.932 | 0.0578926 | -0.10% | 0.55x |
| 6 | NEAR/USD | 58.083 | 2.9735 | +0.07% | 3.43x |
| 7 | DOT/USD | 45.301 | 0.6426 | +0.31% | 0.73x |
| 8 | AVAX/USD | 44.613 | 6.407 | +0.14% | 0.16x |
| 9 | CAP/USD | 43.125 | 0.092999 | -1.10% | 0.35x |
| 10 | PEPE/USD | 42.683 | 3.48e-06 | +0.63% | 2.39x |
| 11 | CC/USD | 33.482 | 0.07454 | +0.01% | 0.20x |
| 12 | BAT/USD | 31.113 | 0.07384 | +0.08% | 0.15x |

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

- Persisted scans: 2478; predictions: 22075; observations: 1501528.
- Matured sampled outcomes across 1/6/24/48h: 57328; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46483041719 · **Generation:** 2478 · **Legacy run:** 46483041719
**Main quote time:** 2026-11-30T18:24:49.283648+00:00 · **Legacy report time:** 2026-11-30T18:25:57.126545+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 772.7 | 74.20 | +1.27% | 0.46x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD | 2.9735 | 73.44 | +0.07% | 3.43x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | SKY/USD | 0.04926 | 67.50 | -0.04% | 1.08x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 4 | TRUMP/USD | 0.7468 | 61.91 | +0.32% | 0.42x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 5 | PEPE/USD | 3.48e-06 | 59.73 | +0.63% | 2.39x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | 2Z/USD | 0.01733 | 59.69 | +0.93% | 0.27x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 7 | XDG/USD | 0.0578926 | 54.96 | -0.10% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DOT/USD | 0.6426 | 44.17 | +0.31% | 0.73x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 9 | AVAX/USD | 6.407 | 36.95 | +0.14% | 0.16x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 10 | CAP/USD | 0.092999 | 31.11 | -1.10% | 0.35x | WEAK 21/100 | EXTREME 85/100 | Do nothing |
| 11 | CC/USD | 0.07454 | 25.54 | +0.01% | 0.20x | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing |
| 12 | BAT/USD | 0.07384 | 22.99 | +0.08% | 0.15x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.005617 | 71.58 | +0.91% | 1.10x | 4206 | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
