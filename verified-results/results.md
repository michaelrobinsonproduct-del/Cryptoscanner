# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T15:58:46.594552+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46281022276
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4c27e6ec2e462ed06b069b68b2062e271e43350e (atomic ledger/results publication)
**Ledger generation:** 2322 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.01116 | 94.234 | 71.955 | +10.39% | +1.46% | 3.41x | 9.0 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | LIGHTER/USD | 2.838 | 77.561 | 71.122 | +11.16% | +1.75% | 0.77x | 14.1 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ZEC/USD | 743.75 | 73.072 | 77.452 | +3.41% | -0.08% | 0.60x | 2.8 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.93 | 72.080 | 78.895 | +3.52% | +0.15% | 0.24x | 1.5 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0579254 | 71.995 | 62.445 | +2.15% | -0.04% | 1.98x | 0.2 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.492e-06 | 71.107 | 67.157 | +3.44% | -0.66% | 1.72x | 5.7 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 72.03 | 65.346 | 69.700 | +2.20% | -0.04% | 0.59x | 1.4 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.0541 | 64.713 | 72.293 | +2.73% | -0.07% | 0.28x | 3.7 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LINK/USD | 9.25141 | 57.648 | 59.194 | +2.34% | -0.13% | 0.91x | 3.6 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1659.19 | 57.397 | 60.553 | +0.80% | -0.01% | 0.69x | 0.1 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.94513 | 55.386 | 59.329 | +0.63% | -0.08% | 0.64x | 0.1 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XBT/USD | 59951.2 | 55.283 | 62.402 | +1.06% | +0.10% | 0.24x | 0.0 | 2026-11-29T15:58:38.879058+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.895 | 64.93 | +0.15% | 0.24x |
| 2 | ZEC/USD | 77.452 | 743.75 | -0.08% | 0.60x |
| 3 | NIGHT/USD | 72.293 | 0.0541 | -0.07% | 0.28x |
| 4 | FUN/USD | 71.955 | 0.01116 | +1.46% | 3.41x |
| 5 | LIGHTER/USD | 71.122 | 2.838 | +1.75% | 0.77x |
| 6 | SOL/USD | 69.700 | 72.03 | -0.04% | 0.59x |
| 7 | PEPE/USD | 67.157 | 3.492e-06 | -0.66% | 1.72x |
| 8 | XDG/USD | 62.445 | 0.0579254 | -0.04% | 1.98x |
| 9 | XBT/USD | 62.402 | 59951.2 | +0.10% | 0.24x |
| 10 | ETH/USD | 60.553 | 1659.19 | -0.01% | 0.69x |
| 11 | XRP/USD | 59.329 | 0.94513 | -0.08% | 0.64x |
| 12 | LINK/USD | 59.194 | 9.25141 | -0.13% | 0.91x |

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

- Persisted scans: 2322; predictions: 20277; observations: 1406512.
- Matured sampled outcomes across 1/6/24/48h: 51402; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46281022276 · **Generation:** 2322 · **Legacy run:** 46281022276
**Main quote time:** 2026-11-29T15:58:46.594552+00:00 · **Legacy report time:** 2026-11-29T15:59:36.330789+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.01116 | 94.23 | +1.46% | 3.41x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | LIGHTER/USD | 2.838 | 77.56 | +1.75% | 0.77x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZEC/USD | 743.75 | 73.07 | -0.08% | 0.60x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | HYPE/USD | 64.93 | 72.08 | +0.15% | 0.24x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD | 0.0579254 | 71.99 | -0.04% | 1.98x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.492e-06 | 71.11 | -0.66% | 1.72x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 72.03 | 65.35 | -0.04% | 0.59x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | NIGHT/USD | 0.0541 | 64.71 | -0.07% | 0.28x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | LINK/USD | 9.25141 | 57.65 | -0.13% | 0.91x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | ETH/USD | 1659.19 | 57.40 | -0.01% | 0.69x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.94513 | 55.39 | -0.08% | 0.64x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XBT/USD | 59951.2 | 55.28 | +0.10% | 0.24x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.01108 | 83.23 | +1.46% | 3.41x | 3900 | STRONG 97/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
