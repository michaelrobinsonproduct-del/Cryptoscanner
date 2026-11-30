# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T06:24:10.655243+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46365516616
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8b9a0f348b00cd6e198469636a2042e05db3177a (atomic ledger/results publication)
**Ledger generation:** 2408 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1668.18 | 71.573 | 60.741 | +0.82% | -0.26% | 2.21x | 0.1 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 759.9 | 60.871 | 61.475 | +1.26% | -0.23% | 1.05x | 4.7 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 66.81 | 56.284 | 63.385 | +1.41% | -0.24% | 0.41x | 3.0 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | PEPE/USD | 3.538e-06 | 55.745 | 57.022 | +1.93% | +0.11% | 0.82x | 2.8 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94181 | 52.247 | 57.978 | +0.43% | -0.11% | 0.48x | 0.1 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SOL/USD | 71.66 | 52.056 | 57.639 | +0.48% | -0.14% | 0.51x | 1.4 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.9858 | 50.180 | 60.837 | +1.07% | -0.20% | 0.03x | 3.3 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SKY/USD | 0.04727 | 41.351 | 36.347 | +0.90% | -0.57% | 1.79x | 6.3 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 9 | AERO/USD | 0.383 | 34.895 | 35.510 | +0.90% | -0.16% | 1.02x | 5.2 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | QNT/USD | 136.64 | 32.880 | 38.861 | +0.44% | -0.82% | 0.81x | 5.1 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 21/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6333 | 30.057 | 33.173 | +0.41% | -0.25% | 0.81x | 4.7 | 2026-11-30T06:24:04.019779+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 63.385 | 66.81 | -0.24% | 0.41x |
| 2 | ZEC/USD | 61.475 | 759.9 | -0.23% | 1.05x |
| 3 | NEAR/USD | 60.837 | 2.9858 | -0.20% | 0.03x |
| 4 | ETH/USD | 60.741 | 1668.18 | -0.26% | 2.21x |
| 5 | XRP/USD | 57.978 | 0.94181 | -0.11% | 0.48x |
| 6 | SOL/USD | 57.639 | 71.66 | -0.14% | 0.51x |
| 7 | PEPE/USD | 57.022 | 3.538e-06 | +0.11% | 0.82x |
| 8 | QNT/USD | 38.861 | 136.64 | -0.82% | 0.81x |
| 9 | SKY/USD | 36.347 | 0.04727 | -0.57% | 1.79x |
| 10 | AERO/USD | 35.510 | 0.383 | -0.16% | 1.02x |
| 11 | DOT/USD | 33.173 | 0.6333 | -0.25% | 0.81x |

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

- Persisted scans: 2408; predictions: 21243; observations: 1458886.
- Matured sampled outcomes across 1/6/24/48h: 54738; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46365516616 · **Generation:** 2408 · **Legacy run:** 46365516616
**Main quote time:** 2026-11-30T06:24:10.655243+00:00 · **Legacy report time:** 2026-11-30T06:24:54.289285+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1668.18 | 71.57 | -0.26% | 2.21x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 759.9 | 60.87 | -0.23% | 1.05x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD | 66.81 | 56.28 | -0.24% | 0.41x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | PEPE/USD | 3.538e-06 | 55.75 | +0.11% | 0.82x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD | 0.94181 | 52.25 | -0.11% | 0.48x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SOL/USD | 71.66 | 52.06 | -0.14% | 0.51x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NEAR/USD | 2.9858 | 50.18 | -0.20% | 0.03x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SKY/USD | 0.04727 | 41.35 | -0.57% | 1.79x | WEAK 41/100 | HIGH 66/100 | Watch |
| 9 | AERO/USD | 0.383 | 34.90 | -0.16% | 1.02x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | QNT/USD | 136.64 | 32.88 | -0.82% | 0.81x | WEAK 21/100 | HIGH 68/100 | Do nothing |
| 11 | DOT/USD | 0.6333 | 30.06 | -0.25% | 0.81x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
