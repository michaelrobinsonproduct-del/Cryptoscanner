# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T14:54:25.036683+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46443273632
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ee7e02b0957aad175adcd6de52d48b71b8c0622a (atomic ledger/results publication)
**Ledger generation:** 2458 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07842 | 78.244 | 67.831 | +8.52% | -0.92% | 4.62x | 25.5 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | 2Z/USD | 0.01699 | 73.147 | 70.231 | +8.35% | +0.30% | 1.14x | 11.8 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0577179 | 63.468 | 54.144 | +0.49% | -0.41% | 2.14x | 3.8 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | RE/USD | 0.21827 | 59.777 | 62.009 | +9.99% | -0.11% | 0.83x | 33.0 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | XNY/USD | 0.004799 | 59.308 | 61.056 | +7.24% | +0.46% | 0.59x | 29.3 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.0729 | 58.304 | 62.419 | +6.10% | +0.19% | 0.49x | 23.3 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | ATOM/USD | 1.1836 | 55.016 | 38.965 | +1.89% | +0.21% | 2.56x | 11.8 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | LUNA/USD | 4.727e-05 | 52.761 | 48.792 | +2.69% | +0.92% | 0.94x | 2.1 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | SKY/USD | 0.048 | 51.256 | 46.808 | +2.45% | -2.11% | 7.68x | 12.5 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 757.43 | 49.541 | 57.446 | +0.93% | -1.16% | 0.79x | 8.2 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6398 | 42.719 | 38.743 | +1.44% | -0.22% | 1.51x | 7.8 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 12 | W/USD | 0.00889 | 41.400 | 28.077 | +0.34% | +0.11% | 2.28x | 11.3 | 2026-11-30T14:54:16.391901+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 70.231 | 0.01699 | +0.30% | 1.14x |
| 2 | USELESS/USD | 67.831 | 0.07842 | -0.92% | 4.62x |
| 3 | SYRUP/USD | 62.419 | 0.0729 | +0.19% | 0.49x |
| 4 | RE/USD | 62.009 | 0.21827 | -0.11% | 0.83x |
| 5 | XNY/USD | 61.056 | 0.004799 | +0.46% | 0.59x |
| 6 | ZEC/USD | 57.446 | 757.43 | -1.16% | 0.79x |
| 7 | XDG/USD | 54.144 | 0.0577179 | -0.41% | 2.14x |
| 8 | LUNA/USD | 48.792 | 4.727e-05 | +0.92% | 0.94x |
| 9 | SKY/USD | 46.808 | 0.048 | -2.11% | 7.68x |
| 10 | ATOM/USD | 38.965 | 1.1836 | +0.21% | 2.56x |
| 11 | DOT/USD | 38.743 | 0.6398 | -0.22% | 1.51x |
| 12 | W/USD | 28.077 | 0.00889 | +0.11% | 2.28x |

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

- Persisted scans: 2458; predictions: 21839; observations: 1489328.
- Matured sampled outcomes across 1/6/24/48h: 56480; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46443273632 · **Generation:** 2458 · **Legacy run:** 46443273632
**Main quote time:** 2026-11-30T14:54:25.036683+00:00 · **Legacy report time:** 2026-11-30T14:55:10.366860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.07842 | 78.24 | -0.92% | 4.62x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 2 | 2Z/USD | 0.01699 | 73.15 | +0.30% | 1.14x | MODERATE 67/100 | VERY_HIGH 80/100 | Watch |
| 3 | XDG/USD | 0.0577179 | 63.47 | -0.41% | 2.14x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | RE/USD | 0.21827 | 59.78 | -0.11% | 0.83x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 5 | XNY/USD | 0.004799 | 59.31 | +0.46% | 0.59x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 6 | SYRUP/USD | 0.0729 | 58.30 | +0.19% | 0.49x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 7 | ATOM/USD | 1.1836 | 55.02 | +0.21% | 2.56x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 8 | LUNA/USD | 4.727e-05 | 52.76 | +0.92% | 0.94x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 9 | SKY/USD | 0.048 | 51.26 | -2.11% | 7.68x | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ZEC/USD | 757.43 | 49.54 | -1.16% | 0.79x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | DOT/USD ⭐ | 0.6398 | 42.72 | -0.22% | 1.51x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 12 | W/USD | 0.00889 | 41.40 | +0.11% | 2.28x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.01148 | 47.42 | +0.44% | 1.57x | 5629 | MODERATE 69/100 | HIGH 60/100 | Watch |
| 2 | DOT/USD ⭐ | 0.6418 | 46.55 | +0.11% | 1.39x | 8141 | MODERATE 68/100 | HIGH 60/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
