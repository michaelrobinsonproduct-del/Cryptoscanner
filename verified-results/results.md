# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T06:14:51.757843+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46364372334
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ecbc153406ede2e9821a34c37235bb8aa4587cd7 (atomic ledger/results publication)
**Ledger generation:** 2407 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 758.64 | 63.568 | 61.217 | +1.10% | -0.10% | 1.29x | 2.9 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1669.33 | 61.872 | 61.227 | +0.89% | -0.15% | 1.14x | 0.1 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0575989 | 58.814 | 55.713 | +0.28% | -0.08% | 1.35x | 0.1 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 66.8 | 57.668 | 63.278 | +1.40% | -0.25% | 0.57x | 3.0 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PEPE/USD | 3.543e-06 | 52.025 | 56.635 | +2.07% | +0.28% | 0.40x | 5.7 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 71.7 | 51.245 | 58.032 | +0.53% | -0.15% | 0.40x | 1.4 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.94114 | 50.958 | 57.477 | +0.36% | -0.24% | 0.47x | 0.1 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.9835 | 49.974 | 60.122 | +1.00% | -0.13% | 0.05x | 3.7 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | AVAX/USD | 6.41 | 35.483 | 43.455 | +0.38% | -0.26% | 0.34x | 1.6 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | QNT/USD | 136.85 | 34.740 | 39.588 | +0.60% | -0.14% | 0.59x | 5.8 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6329 | 32.691 | 34.286 | +0.35% | -0.17% | 0.93x | 1.6 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | ME/USD | 0.0323 | 19.928 | 17.550 | +0.31% | +0.00% | 1.24x | 31.0 | 2026-11-30T06:14:43.131163+00:00 | Not calibrated | WEAK 25/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 63.278 | 66.8 | -0.25% | 0.57x |
| 2 | ETH/USD | 61.227 | 1669.33 | -0.15% | 1.14x |
| 3 | ZEC/USD | 61.217 | 758.64 | -0.10% | 1.29x |
| 4 | NEAR/USD | 60.122 | 2.9835 | -0.13% | 0.05x |
| 5 | SOL/USD | 58.032 | 71.7 | -0.15% | 0.40x |
| 6 | XRP/USD | 57.477 | 0.94114 | -0.24% | 0.47x |
| 7 | PEPE/USD | 56.635 | 3.543e-06 | +0.28% | 0.40x |
| 8 | XDG/USD | 55.713 | 0.0575989 | -0.08% | 1.35x |
| 9 | AVAX/USD | 43.455 | 6.41 | -0.26% | 0.34x |
| 10 | QNT/USD | 39.588 | 136.85 | -0.14% | 0.59x |
| 11 | DOT/USD | 34.286 | 0.6329 | -0.17% | 0.93x |
| 12 | ME/USD | 17.550 | 0.0323 | +0.00% | 1.24x |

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

- Persisted scans: 2407; predictions: 21232; observations: 1458277.
- Matured sampled outcomes across 1/6/24/48h: 54701; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46364372334 · **Generation:** 2407 · **Legacy run:** 46364372334
**Main quote time:** 2026-11-30T06:14:51.757843+00:00 · **Legacy report time:** 2026-11-30T06:15:52.018017+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 758.64 | 63.57 | -0.10% | 1.29x | WEAK 42/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1669.33 | 61.87 | -0.15% | 1.14x | WEAK 41/100 | HIGH 68/100 | Watch |
| 3 | XDG/USD | 0.0575989 | 58.81 | -0.08% | 1.35x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 66.8 | 57.67 | -0.25% | 0.57x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PEPE/USD | 3.543e-06 | 52.03 | +0.28% | 0.40x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 71.7 | 51.25 | -0.15% | 0.40x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XRP/USD | 0.94114 | 50.96 | -0.24% | 0.47x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NEAR/USD | 2.9835 | 49.97 | -0.13% | 0.05x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | AVAX/USD | 6.41 | 35.48 | -0.26% | 0.34x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | QNT/USD | 136.85 | 34.74 | -0.14% | 0.59x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DOT/USD | 0.6329 | 32.69 | -0.17% | 0.93x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | ME/USD | 0.0323 | 19.93 | +0.00% | 1.24x | WEAK 25/100 | EXTREME 86/100 | Do nothing |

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
