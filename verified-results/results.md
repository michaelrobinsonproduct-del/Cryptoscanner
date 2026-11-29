# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T15:18:43.852333+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46277291300
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 48a0b269160c440e71a98dc6520d7cd0fb4cb804 (atomic ledger/results publication)
**Ledger generation:** 2318 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0545 | 86.977 | 78.541 | +3.49% | +0.82% | 1.44x | 1.8 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XDG/USD | 0.057914 | 77.151 | 61.790 | +2.13% | +0.07% | 2.76x | 1.1 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 9.25781 | 74.698 | 60.655 | +2.41% | -0.19% | 9.38x | 1.7 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6632 | 68.931 | 53.608 | +1.24% | +0.20% | 2.43x | 1.5 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 71.92 | 68.425 | 68.607 | +2.04% | +0.00% | 0.98x | 1.4 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 6 | FUN/USD | 0.01098 | 66.200 | 71.784 | +8.61% | -0.18% | 0.53x | 9.1 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | PEPE/USD | 3.499e-06 | 65.348 | 69.857 | +3.64% | +0.09% | 0.51x | 2.9 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 64.46 | 64.526 | 72.093 | +2.77% | -0.12% | 0.31x | 4.7 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.787 | 63.613 | 70.804 | +9.17% | -0.18% | 0.37x | 14.4 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | PUMP/USD | 0.002628 | 62.923 | 56.045 | +3.51% | +0.04% | 1.67x | 3.8 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ZEC/USD | 735 | 62.598 | 68.240 | +2.19% | -0.08% | 0.48x | 4.2 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | OP/USD | 0.0714 | 58.779 | 60.440 | +4.69% | -1.66% | 1.66x | 14.0 | 2026-11-29T15:18:35.786709+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.541 | 0.0545 | +0.82% | 1.44x |
| 2 | HYPE/USD | 72.093 | 64.46 | -0.12% | 0.31x |
| 3 | FUN/USD | 71.784 | 0.01098 | -0.18% | 0.53x |
| 4 | LIGHTER/USD | 70.804 | 2.787 | -0.18% | 0.37x |
| 5 | PEPE/USD | 69.857 | 3.499e-06 | +0.09% | 0.51x |
| 6 | SOL/USD | 68.607 | 71.92 | +0.00% | 0.98x |
| 7 | ZEC/USD | 68.240 | 735 | -0.08% | 0.48x |
| 8 | XDG/USD | 61.790 | 0.057914 | +0.07% | 2.76x |
| 9 | LINK/USD | 60.655 | 9.25781 | -0.19% | 9.38x |
| 10 | OP/USD | 60.440 | 0.0714 | -1.66% | 1.66x |
| 11 | PUMP/USD | 56.045 | 0.002628 | +0.04% | 1.67x |
| 12 | SUI/USD | 53.608 | 0.6632 | +0.20% | 2.43x |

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

- Persisted scans: 2318; predictions: 20229; observations: 1404076.
- Matured sampled outcomes across 1/6/24/48h: 51263; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46277291300 · **Generation:** 2318 · **Legacy run:** 46277291300
**Main quote time:** 2026-11-29T15:18:43.852333+00:00 · **Legacy report time:** 2026-11-29T15:19:35.793220+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0545 | 86.98 | +0.82% | 1.44x | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.057914 | 77.15 | +0.07% | 2.76x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 9.25781 | 74.70 | -0.19% | 9.38x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6632 | 68.93 | +0.20% | 2.43x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 71.92 | 68.43 | +0.00% | 0.98x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 6 | FUN/USD | 0.01098 | 66.20 | -0.18% | 0.53x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 7 | PEPE/USD | 3.499e-06 | 65.35 | +0.09% | 0.51x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 64.46 | 64.53 | -0.12% | 0.31x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | LIGHTER/USD | 2.787 | 63.61 | -0.18% | 0.37x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 10 | PUMP/USD | 0.002628 | 62.92 | +0.04% | 1.67x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 11 | ZEC/USD | 735 | 62.60 | -0.08% | 0.48x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | OP/USD | 0.0714 | 58.78 | -1.66% | 1.66x | WEAK 44/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05446 | 93.54 | +0.82% | 1.44x | 20922 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0579559 | 80.01 | +0.07% | 2.76x | 6364 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6644 | 66.79 | +0.20% | 2.43x | 4749 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, XDG/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
