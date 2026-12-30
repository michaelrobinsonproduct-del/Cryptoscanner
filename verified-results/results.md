# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T17:15:06.226133+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52799225769
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b23237ab05d898216ab935f54c69981535a42ae7 (atomic ledger/results publication)
**Ledger generation:** 5965 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1241 | 92.307 | 79.195 | +6.25% | +0.41% | 2.11x | 8.1 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09564 | 91.589 | 98.675 | +6.76% | -0.26% | 0.42x | 2.1 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4479 | 91.343 | 97.137 | +7.39% | +0.11% | 0.37x | 5.7 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 947.13 | 90.872 | 97.887 | +9.52% | -0.30% | 0.45x | 4.2 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003513 | 85.680 | 87.402 | +7.20% | -0.28% | 0.97x | 8.5 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 6 | UNI/USD | 4.7701 | 84.808 | 92.869 | +5.69% | +0.10% | 0.15x | 4.0 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11898 | 84.504 | 84.112 | +4.70% | +1.14% | 0.47x | 7.6 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.304 | 74.339 | 74.789 | +4.77% | -0.69% | 1.30x | 8.7 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1568.22 | 68.485 | 69.563 | +2.08% | -0.08% | 0.93x | 0.1 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 48656 | 66.620 | 64.217 | +1.32% | +0.04% | 1.22x | 0.0 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04199 | 65.465 | 74.049 | +2.89% | -0.05% | 0.17x | 2.4 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.835e-06 | 62.164 | 48.075 | +1.78% | -0.18% | 7.57x | 5.2 | 2026-12-30T17:14:57.551634+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.675 | 0.09564 | -0.26% | 0.42x |
| 2 | ZEC/USD | 97.887 | 947.13 | -0.30% | 0.45x |
| 3 | NEAR/USD | 97.137 | 2.4479 | +0.11% | 0.37x |
| 4 | UNI/USD | 92.869 | 4.7701 | +0.10% | 0.15x |
| 5 | PENGU/USD | 87.402 | 0.003513 | -0.28% | 0.97x |
| 6 | ALGO/USD | 84.112 | 0.11898 | +1.14% | 0.47x |
| 7 | ENA/USD | 79.195 | 0.1241 | +0.41% | 2.11x |
| 8 | LIGHTER/USD | 74.789 | 2.304 | -0.69% | 1.30x |
| 9 | NIGHT/USD | 74.049 | 0.04199 | -0.05% | 0.17x |
| 10 | ETH/USD | 69.563 | 1568.22 | -0.08% | 0.93x |
| 11 | XBT/USD | 64.217 | 48656 | +0.04% | 1.22x |
| 12 | PEPE/USD | 48.075 | 3.835e-06 | -0.18% | 7.57x |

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

- Persisted scans: 5965; predictions: 57610; observations: 3602351.
- Matured sampled outcomes across 1/6/24/48h: 175814; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52799225769 · **Generation:** 5965 · **Legacy run:** 52799225769
**Main quote time:** 2026-12-30T17:15:06.226133+00:00 · **Legacy report time:** 2026-12-30T17:15:47.508026+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1241 | 92.31 | +0.41% | 2.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.09564 | 91.59 | -0.26% | 0.42x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 2.4479 | 91.34 | +0.11% | 0.37x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 947.13 | 90.87 | -0.30% | 0.45x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.003513 | 85.68 | -0.28% | 0.97x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 6 | UNI/USD | 4.7701 | 84.81 | +0.10% | 0.15x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | ALGO/USD | 0.11898 | 84.50 | +1.14% | 0.47x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | LIGHTER/USD | 2.304 | 74.34 | -0.69% | 1.30x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1568.22 | 68.48 | -0.08% | 0.93x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 48656 | 66.62 | +0.04% | 1.22x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 11 | NIGHT/USD | 0.04199 | 65.46 | -0.05% | 0.17x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | PEPE/USD | 3.835e-06 | 62.16 | -0.18% | 7.57x | MODERATE 61/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.124 | 86.12 | +0.81% | 5.00x | 4339 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
