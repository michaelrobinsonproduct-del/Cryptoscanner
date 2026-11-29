# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T14:39:28.229728+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46273583372
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b89aed288ff1f37acc5e90d9f52cb20ffe326e82 (atomic ledger/results publication)
**Ledger generation:** 2314 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.505e-06 | 90.059 | 69.438 | +3.82% | +1.12% | 6.29x | 5.7 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FUN/USD | 0.0109 | 83.833 | 71.699 | +7.81% | +1.32% | 1.55x | 9.2 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | LIGHTER/USD | 2.764 | 78.731 | 72.365 | +8.26% | +1.36% | 0.96x | 10.9 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ETH/USD | 1658.52 | 76.967 | 60.269 | +0.76% | +0.34% | 17.60x | 0.1 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 59903.4 | 74.643 | 61.838 | +0.98% | +0.34% | 2.11x | 0.0 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 72 | 70.202 | 69.402 | +2.16% | +0.67% | 0.74x | 1.4 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 64.1 | 69.956 | 68.841 | +2.20% | +0.86% | 0.68x | 3.1 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | OP/USD | 0.0721 | 67.137 | 67.549 | +5.72% | +0.56% | 0.68x | 13.9 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.05383 | 65.772 | 69.624 | +2.22% | -0.02% | 0.62x | 1.9 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0576393 | 65.154 | 58.917 | +1.65% | +0.63% | 1.31x | 0.5 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LTC/USD | 44.21 | 61.751 | 54.207 | +1.01% | +0.91% | 1.30x | 4.5 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ZEC/USD | 730 | 58.994 | 63.427 | +1.50% | +0.86% | 0.13x | 4.1 | 2026-11-29T14:39:20.075441+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LIGHTER/USD | 72.365 | 2.764 | +1.36% | 0.96x |
| 2 | FUN/USD | 71.699 | 0.0109 | +1.32% | 1.55x |
| 3 | NIGHT/USD | 69.624 | 0.05383 | -0.02% | 0.62x |
| 4 | PEPE/USD | 69.438 | 3.505e-06 | +1.12% | 6.29x |
| 5 | SOL/USD | 69.402 | 72 | +0.67% | 0.74x |
| 6 | HYPE/USD | 68.841 | 64.1 | +0.86% | 0.68x |
| 7 | OP/USD | 67.549 | 0.0721 | +0.56% | 0.68x |
| 8 | ZEC/USD | 63.427 | 730 | +0.86% | 0.13x |
| 9 | XBT/USD | 61.838 | 59903.4 | +0.34% | 2.11x |
| 10 | ETH/USD | 60.269 | 1658.52 | +0.34% | 17.60x |
| 11 | XDG/USD | 58.917 | 0.0576393 | +0.63% | 1.31x |
| 12 | LTC/USD | 54.207 | 44.21 | +0.91% | 1.30x |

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

- Persisted scans: 2314; predictions: 20181; observations: 1401640.
- Matured sampled outcomes across 1/6/24/48h: 51141; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46273583372 · **Generation:** 2314 · **Legacy run:** 46273583372
**Main quote time:** 2026-11-29T14:39:28.229728+00:00 · **Legacy report time:** 2026-11-29T14:40:13.399083+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.505e-06 | 90.06 | +1.12% | 6.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD ⭐ | 0.0109 | 83.83 | +1.32% | 1.55x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 3 | LIGHTER/USD | 2.764 | 78.73 | +1.36% | 0.96x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 4 | ETH/USD ⭐ | 1658.52 | 76.97 | +0.34% | 17.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 59903.4 | 74.64 | +0.34% | 2.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 72 | 70.20 | +0.67% | 0.74x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD ⭐ | 64.1 | 69.96 | +0.86% | 0.68x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 8 | OP/USD | 0.0721 | 67.14 | +0.56% | 0.68x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 9 | NIGHT/USD | 0.05383 | 65.77 | -0.02% | 0.62x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD | 0.0576393 | 65.15 | +0.63% | 1.31x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | LTC/USD | 44.21 | 61.75 | +0.91% | 1.30x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 12 | ZEC/USD | 730 | 58.99 | +0.86% | 0.13x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.509e-06 | 92.39 | +0.72% | 8.42x | 5920 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 64.14 | 81.06 | +0.60% | 2.58x | 14506 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FUN/USD ⭐ | 0.0109 | 80.18 | +2.16% | 1.74x | 3706 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1658.78 | 70.16 | +0.34% | 9.51x | 34121 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 59925 | 65.53 | +0.46% | 1.00x | 118737 | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | PUMP/USD | 0.00261 | 58.80 | +0.42% | 1.08x | 2602 | MODERATE 64/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PEPE/USD, FUN/USD, ETH/USD, XBT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
