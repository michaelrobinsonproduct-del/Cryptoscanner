# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T14:28:37.880965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46272666457
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 724ad120167573f7d7c2dd8285374e458d26d12b (atomic ledger/results publication)
**Ledger generation:** 2312 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01656 | 85.952 | 62.705 | +5.41% | +2.53% | 2.06x | 12.1 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | FUN/USD | 0.01068 | 72.538 | 66.034 | +5.64% | +0.09% | 1.60x | 9.4 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 3 | OP/USD | 0.0712 | 69.246 | 58.139 | +4.40% | +1.12% | 1.55x | 14.0 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 4 | SOL/USD | 71.61 | 67.339 | 65.525 | +1.60% | +0.06% | 1.15x | 1.4 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.734 | 65.078 | 66.777 | +7.09% | -0.07% | 0.87x | 21.9 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 63.75 | 59.584 | 64.926 | +1.64% | +0.17% | 0.38x | 3.1 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LINK/USD | 9.28194 | 58.434 | 61.455 | +2.68% | +0.28% | 0.56x | 4.7 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.0535 | 57.969 | 65.231 | +1.60% | -0.58% | 0.56x | 1.9 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.472e-06 | 57.519 | 62.144 | +2.84% | +0.87% | 0.10x | 5.8 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0572963 | 55.103 | 54.414 | +1.04% | -0.06% | 1.10x | 0.6 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 59602.8 | 53.638 | 58.291 | +0.47% | -0.01% | 0.54x | 0.0 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.3321 | 53.366 | 43.101 | +1.90% | +0.24% | 1.91x | 3.0 | 2026-11-29T14:28:30.073734+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LIGHTER/USD | 66.777 | 2.734 | -0.07% | 0.87x |
| 2 | FUN/USD | 66.034 | 0.01068 | +0.09% | 1.60x |
| 3 | SOL/USD | 65.525 | 71.61 | +0.06% | 1.15x |
| 4 | NIGHT/USD | 65.231 | 0.0535 | -0.58% | 0.56x |
| 5 | HYPE/USD | 64.926 | 63.75 | +0.17% | 0.38x |
| 6 | 2Z/USD | 62.705 | 0.01656 | +2.53% | 2.06x |
| 7 | PEPE/USD | 62.144 | 3.472e-06 | +0.87% | 0.10x |
| 8 | LINK/USD | 61.455 | 9.28194 | +0.28% | 0.56x |
| 9 | XBT/USD | 58.291 | 59602.8 | -0.01% | 0.54x |
| 10 | OP/USD | 58.139 | 0.0712 | +1.12% | 1.55x |
| 11 | XDG/USD | 54.414 | 0.0572963 | -0.06% | 1.10x |
| 12 | TIA/USD | 43.101 | 0.3321 | +0.24% | 1.91x |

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

- Persisted scans: 2312; predictions: 20157; observations: 1400422.
- Matured sampled outcomes across 1/6/24/48h: 51113; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46272666457 · **Generation:** 2312 · **Legacy run:** 46272666457
**Main quote time:** 2026-11-29T14:28:37.880965+00:00 · **Legacy report time:** 2026-11-29T14:29:19.567449+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01656 | 85.95 | +2.53% | 2.06x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | FUN/USD ⭐ | 0.01068 | 72.54 | +0.09% | 1.60x | STRONG 81/100 | HIGH 67/100 | Watch |
| 3 | OP/USD ⭐ | 0.0712 | 69.25 | +1.12% | 1.55x | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 71.61 | 67.34 | +0.06% | 1.15x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | LIGHTER/USD | 2.734 | 65.08 | -0.07% | 0.87x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 6 | HYPE/USD | 63.75 | 59.58 | +0.17% | 0.38x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | LINK/USD | 9.28194 | 58.43 | +0.28% | 0.56x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.0535 | 57.97 | -0.58% | 0.56x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEPE/USD | 3.472e-06 | 57.52 | +0.87% | 0.10x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0572963 | 55.10 | -0.06% | 1.10x | WEAK 38/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 59602.8 | 53.64 | -0.01% | 0.54x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TIA/USD | 0.3321 | 53.37 | +0.24% | 1.91x | STRONG 72/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | OP/USD ⭐ | 0.0712 | 78.18 | +1.12% | 1.55x | 3024 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | FUN/USD ⭐ | 0.01068 | 73.45 | +0.09% | 1.60x | 3677 | STRONG 82/100 | HIGH 67/100 | Watch |
| 3 | 2Z/USD ⭐ | 0.01657 | 70.25 | +2.53% | 2.06x | 1188 | STRONG 95/100 | VERY_HIGH 73/100 | Watch |
| 4 | SOL/USD ⭐ | 71.61 | 69.23 | +0.06% | 1.15x | 35577 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** 2Z/USD, FUN/USD, OP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
