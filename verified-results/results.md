# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T15:28:47.841661+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46278252027
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9ddc36810498e13e132807c2de8ccfde2076dd15 (atomic ledger/results publication)
**Ledger generation:** 2319 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0546 | 98.479 | 78.957 | +3.68% | +0.90% | 3.79x | 3.7 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 737.06 | 87.528 | 69.097 | +2.48% | +0.69% | 6.30x | 6.5 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LIGHTER/USD | 2.795 | 78.509 | 74.440 | +9.48% | +0.58% | 1.12x | 7.2 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.62 | 74.997 | 74.658 | +3.03% | +0.47% | 0.80x | 3.1 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0577942 | 74.507 | 60.703 | +1.92% | -0.24% | 3.24x | 0.7 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6638 | 69.330 | 53.898 | +1.33% | +0.45% | 2.32x | 1.5 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 71.98 | 69.250 | 69.203 | +2.13% | +0.07% | 0.97x | 1.4 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 184.316 | 62.798 | 58.393 | +1.38% | +0.49% | 1.20x | 3.5 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | OP/USD | 0.0716 | 61.872 | 62.532 | +4.99% | -0.28% | 1.07x | 14.0 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.496e-06 | 61.727 | 69.182 | +3.55% | -0.31% | 0.41x | 2.9 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | FUN/USD | 0.01102 | 61.521 | 62.726 | +9.00% | +0.73% | 0.51x | 27.2 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | XBT/USD | 59888.3 | 58.930 | 61.660 | +0.95% | +0.03% | 0.71x | 0.0 | 2026-11-29T15:28:41.898556+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.957 | 0.0546 | +0.90% | 3.79x |
| 2 | HYPE/USD | 74.658 | 64.62 | +0.47% | 0.80x |
| 3 | LIGHTER/USD | 74.440 | 2.795 | +0.58% | 1.12x |
| 4 | SOL/USD | 69.203 | 71.98 | +0.07% | 0.97x |
| 5 | PEPE/USD | 69.182 | 3.496e-06 | -0.31% | 0.41x |
| 6 | ZEC/USD | 69.097 | 737.06 | +0.69% | 6.30x |
| 7 | FUN/USD | 62.726 | 0.01102 | +0.73% | 0.51x |
| 8 | OP/USD | 62.532 | 0.0716 | -0.28% | 1.07x |
| 9 | XBT/USD | 61.660 | 59888.3 | +0.03% | 0.71x |
| 10 | XDG/USD | 60.703 | 0.0577942 | -0.24% | 3.24x |
| 11 | TAO/USD | 58.393 | 184.316 | +0.49% | 1.20x |
| 12 | SUI/USD | 53.898 | 0.6638 | +0.45% | 2.32x |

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

- Persisted scans: 2319; predictions: 20241; observations: 1404685.
- Matured sampled outcomes across 1/6/24/48h: 51297; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46278252027 · **Generation:** 2319 · **Legacy run:** 46278252027
**Main quote time:** 2026-11-29T15:28:47.841661+00:00 · **Legacy report time:** 2026-11-29T15:29:31.913690+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0546 | 98.48 | +0.90% | 3.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 737.06 | 87.53 | +0.69% | 6.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LIGHTER/USD ⭐ | 2.795 | 78.51 | +0.58% | 1.12x | STRONG 84/100 | HIGH 67/100 | Watch |
| 4 | HYPE/USD | 64.62 | 75.00 | +0.47% | 0.80x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD | 0.0577942 | 74.51 | -0.24% | 3.24x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD | 0.6638 | 69.33 | +0.45% | 2.32x | STRONG 90/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 71.98 | 69.25 | +0.07% | 0.97x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD ⭐ | 184.316 | 62.80 | +0.49% | 1.20x | STRONG 76/100 | HIGH 62/100 | Watch |
| 9 | OP/USD | 0.0716 | 61.87 | -0.28% | 1.07x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 10 | PEPE/USD | 3.496e-06 | 61.73 | -0.31% | 0.41x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | FUN/USD | 0.01102 | 61.52 | +0.73% | 0.51x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 12 | XBT/USD | 59888.3 | 58.93 | +0.03% | 0.71x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05461 | 99.83 | +0.90% | 3.79x | 20813 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DRV/USD | 0.36094 | 82.32 | +0.93% | 9.53x | 2860 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD ⭐ | 737.02 | 82.24 | +0.69% | 6.30x | 17283 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD | 0.002635 | 79.10 | +0.50% | 10.33x | 2710 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 5 | LIGHTER/USD ⭐ | 2.801 | 67.01 | +0.58% | 1.12x | 1799 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 6 | TAO/USD ⭐ | 184.3015 | 62.00 | +0.49% | 1.20x | 6398 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, ZEC/USD, LIGHTER/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
