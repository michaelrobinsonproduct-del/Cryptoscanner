# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T21:19:17.008857+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46311032958
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 92f43926d2d1a63bd7e883f28a5dfd23e53df0df (atomic ledger/results publication)
**Ledger generation:** 2354 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.118 | 87.010 | 72.010 | +10.90% | +0.00% | 6.25x | 8.5 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ZEC/USD | 737.91 | 76.625 | 72.301 | +2.60% | -0.59% | 1.73x | 1.8 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZRO/USD | 1.132 | 75.822 | 72.649 | +6.79% | -0.53% | 1.58x | 17.7 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.85 | 74.708 | 78.001 | +3.40% | -0.69% | 1.02x | 1.5 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TAO/USD | 184.5547 | 74.190 | 62.451 | +1.51% | -0.65% | 5.21x | 5.2 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 59833.8 | 73.775 | 61.017 | +0.86% | -0.45% | 5.12x | 0.0 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.05051 | 73.571 | 64.963 | +7.90% | -0.08% | 1.90x | 21.8 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | SOL/USD | 71.28 | 73.279 | 62.244 | +1.14% | -0.79% | 5.65x | 1.4 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.05491 | 72.066 | 82.176 | +4.27% | -0.72% | 0.35x | 5.5 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0573604 | 70.430 | 59.062 | +1.15% | -0.73% | 6.60x | 1.0 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.464e-06 | 69.398 | 61.738 | +2.61% | -1.17% | 2.35x | 2.9 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Watch | WATCH |
| 12 | LINK/USD | 9.18063 | 65.171 | 53.689 | +1.56% | -0.70% | 21.29x | 2.7 | 2026-11-29T21:19:08.945291+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 82.176 | 0.05491 | -0.72% | 0.35x |
| 2 | HYPE/USD | 78.001 | 64.85 | -0.69% | 1.02x |
| 3 | ZRO/USD | 72.649 | 1.132 | -0.53% | 1.58x |
| 4 | ZEC/USD | 72.301 | 737.91 | -0.59% | 1.73x |
| 5 | PONS/USD | 72.010 | 0.118 | +0.00% | 6.25x |
| 6 | TRUST/USD | 64.963 | 0.05051 | -0.08% | 1.90x |
| 7 | TAO/USD | 62.451 | 184.5547 | -0.65% | 5.21x |
| 8 | SOL/USD | 62.244 | 71.28 | -0.79% | 5.65x |
| 9 | PEPE/USD | 61.738 | 3.464e-06 | -1.17% | 2.35x |
| 10 | XBT/USD | 61.017 | 59833.8 | -0.45% | 5.12x |
| 11 | XDG/USD | 59.062 | 0.0573604 | -0.73% | 6.60x |
| 12 | LINK/USD | 53.689 | 9.18063 | -0.70% | 21.29x |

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

- Persisted scans: 2354; predictions: 20661; observations: 1426000.
- Matured sampled outcomes across 1/6/24/48h: 52568; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46311032958 · **Generation:** 2354 · **Legacy run:** 46311032958
**Main quote time:** 2026-11-29T21:19:17.008857+00:00 · **Legacy report time:** 2026-11-29T21:20:03.579019+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.118 | 87.01 | +0.00% | 6.25x | STRONG 89/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD | 737.91 | 76.63 | -0.59% | 1.73x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | ZRO/USD | 1.132 | 75.82 | -0.53% | 1.58x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD | 64.85 | 74.71 | -0.69% | 1.02x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | TAO/USD | 184.5547 | 74.19 | -0.65% | 5.21x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD ⭐ | 59833.8 | 73.78 | -0.45% | 5.12x | STRONG 77/100 | HIGH 61/100 | Watch |
| 7 | TRUST/USD | 0.05051 | 73.57 | -0.08% | 1.90x | MODERATE 47/100 | EXTREME 85/100 | Do nothing |
| 8 | SOL/USD | 71.28 | 73.28 | -0.79% | 5.65x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | NIGHT/USD | 0.05491 | 72.07 | -0.72% | 0.35x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0573604 | 70.43 | -0.73% | 6.60x | STRONG 75/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD ⭐ | 3.464e-06 | 69.40 | -1.17% | 2.35x | STRONG 75/100 | HIGH 65/100 | Watch |
| 12 | LINK/USD | 9.18063 | 65.17 | -0.70% | 21.29x | MODERATE 63/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.47e-06 | 72.53 | +0.46% | 2.68x | 6993 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0574134 | 72.26 | +0.31% | 3.95x | 7336 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 59898.6 | 72.00 | +0.13% | 7.05x | 126323 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, XDG/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
