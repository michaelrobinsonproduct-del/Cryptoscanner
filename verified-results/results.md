# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T01:59:23.576163+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46337633644
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e332be03398209d1e9fca7aeb4e0937ee9ea67e1 (atomic ledger/results publication)
**Ledger generation:** 2382 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 764.57 | 68.503 | 64.209 | +1.89% | +2.20% | 0.33x | 8.0 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 411.75 | 66.985 | 57.261 | +0.98% | +0.71% | 1.62x | 9.2 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024577 | 53.106 | 49.385 | +3.02% | +0.38% | 1.18x | 5.7 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.5e-06 | 47.648 | 51.263 | +0.84% | +1.00% | 0.14x | 2.9 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XTZ/USD | 0.2268 | 39.385 | 43.513 | +2.45% | +0.47% | 0.35x | 9.3 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | QNT/USD | 136.41 | 39.309 | 35.452 | +0.27% | +0.59% | 1.09x | 8.1 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.07302 | 34.520 | 32.794 | +1.05% | +1.22% | 0.56x | 16.4 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | FUN/USD | 0.01136 | 28.171 | 32.524 | +0.62% | +0.71% | 0.21x | 8.8 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | ZEREBRO/USD | 0.02075 | 24.776 | 23.692 | +0.73% | +0.34% | 0.94x | 24.2 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | BAT/USD | 0.07376 | 23.333 | 19.606 | +0.31% | +0.79% | 0.98x | 27.2 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | SPACE/USD | 0.005433 | 17.292 | 28.622 | +0.39% | -1.04% | 0.39x | 11.0 | 2026-11-30T01:59:17.023226+00:00 | Not calibrated | WEAK 9/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 64.209 | 764.57 | +2.20% | 0.33x |
| 2 | XMR/USD | 57.261 | 411.75 | +0.71% | 1.62x |
| 3 | PEPE/USD | 51.263 | 3.5e-06 | +1.00% | 0.14x |
| 4 | SENT/USD | 49.385 | 0.024577 | +0.38% | 1.18x |
| 5 | XTZ/USD | 43.513 | 0.2268 | +0.47% | 0.35x |
| 6 | QNT/USD | 35.452 | 136.41 | +0.59% | 1.09x |
| 7 | USELESS/USD | 32.794 | 0.07302 | +1.22% | 0.56x |
| 8 | FUN/USD | 32.524 | 0.01136 | +0.71% | 0.21x |
| 9 | SPACE/USD | 28.622 | 0.005433 | -1.04% | 0.39x |
| 10 | ZEREBRO/USD | 23.692 | 0.02075 | +0.34% | 0.94x |
| 11 | BAT/USD | 19.606 | 0.07376 | +0.79% | 0.98x |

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

- Persisted scans: 2382; predictions: 20937; observations: 1443052.
- Matured sampled outcomes across 1/6/24/48h: 53649; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46337633644 · **Generation:** 2382 · **Legacy run:** 46337633644
**Main quote time:** 2026-11-30T01:59:23.576163+00:00 · **Legacy report time:** 2026-11-30T02:00:26.030677+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 764.57 | 68.50 | +2.20% | 0.33x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD ⭐ | 411.75 | 66.99 | +0.71% | 1.62x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | SENT/USD | 0.024577 | 53.11 | +0.38% | 1.18x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 4 | PEPE/USD | 3.5e-06 | 47.65 | +1.00% | 0.14x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 5 | XTZ/USD | 0.2268 | 39.38 | +0.47% | 0.35x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 6 | QNT/USD | 136.41 | 39.31 | +0.59% | 1.09x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 7 | USELESS/USD ⭐ | 0.07302 | 34.52 | +1.22% | 0.56x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 8 | FUN/USD | 0.01136 | 28.17 | +0.71% | 0.21x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |
| 9 | ZEREBRO/USD | 0.02075 | 24.78 | +0.34% | 0.94x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 10 | BAT/USD | 0.07376 | 23.33 | +0.79% | 0.98x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 11 | SPACE/USD | 0.005433 | 17.29 | -1.04% | 0.39x | WEAK 9/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 411.09 | 65.19 | +0.61% | 1.50x | 11308 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.07309 | 33.78 | +0.29% | 1.28x | 1898 | MODERATE 57/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XMR/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
