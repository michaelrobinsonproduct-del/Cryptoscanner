# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T15:38:27.035212+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46279184851
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 7b56fd3f3ff27a8209b1874a2956c372ba41884f (atomic ledger/results publication)
**Ledger generation:** 2320 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 744.03 | 93.665 | 76.111 | +3.45% | +0.51% | 7.75x | 6.1 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.05401 | 85.060 | 67.391 | +2.56% | +0.53% | 3.46x | 11.1 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0578695 | 76.358 | 61.506 | +2.05% | -0.03% | 3.45x | 2.3 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | W/USD | 0.00921 | 75.168 | 62.883 | +6.11% | +0.55% | 1.95x | 21.8 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | HYPE/USD | 64.72 | 74.678 | 75.776 | +3.19% | +0.43% | 0.67x | 3.1 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002635 | 74.292 | 58.340 | +3.78% | +0.19% | 12.94x | 3.8 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SOL/USD | 72.05 | 70.186 | 69.899 | +2.23% | +0.07% | 0.99x | 1.4 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.812 | 69.789 | 69.185 | +10.14% | +0.97% | 0.58x | 17.8 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.504e-06 | 68.896 | 71.037 | +3.79% | +0.14% | 0.71x | 2.9 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6636 | 67.469 | 53.071 | +1.30% | -0.12% | 2.73x | 3.0 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | FUN/USD | 0.01101 | 61.279 | 67.231 | +8.90% | +0.18% | 0.31x | 18.2 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.3364 | 61.064 | 52.388 | +3.22% | +0.27% | 1.73x | 3.0 | 2026-11-29T15:38:20.201933+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.111 | 744.03 | +0.51% | 7.75x |
| 2 | HYPE/USD | 75.776 | 64.72 | +0.43% | 0.67x |
| 3 | PEPE/USD | 71.037 | 3.504e-06 | +0.14% | 0.71x |
| 4 | SOL/USD | 69.899 | 72.05 | +0.07% | 0.99x |
| 5 | LIGHTER/USD | 69.185 | 2.812 | +0.97% | 0.58x |
| 6 | NIGHT/USD | 67.391 | 0.05401 | +0.53% | 3.46x |
| 7 | FUN/USD | 67.231 | 0.01101 | +0.18% | 0.31x |
| 8 | W/USD | 62.883 | 0.00921 | +0.55% | 1.95x |
| 9 | XDG/USD | 61.506 | 0.0578695 | -0.03% | 3.45x |
| 10 | PUMP/USD | 58.340 | 0.002635 | +0.19% | 12.94x |
| 11 | SUI/USD | 53.071 | 0.6636 | -0.12% | 2.73x |
| 12 | TIA/USD | 52.388 | 0.3364 | +0.27% | 1.73x |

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

- Persisted scans: 2320; predictions: 20253; observations: 1405294.
- Matured sampled outcomes across 1/6/24/48h: 51332; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46279184851 · **Generation:** 2320 · **Legacy run:** 46279184851
**Main quote time:** 2026-11-29T15:38:27.035212+00:00 · **Legacy report time:** 2026-11-29T15:39:05.340423+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 744.03 | 93.67 | +0.51% | 7.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.05401 | 85.06 | +0.53% | 3.46x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XDG/USD | 0.0578695 | 76.36 | -0.03% | 3.45x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | W/USD | 0.00921 | 75.17 | +0.55% | 1.95x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 5 | HYPE/USD | 64.72 | 74.68 | +0.43% | 0.67x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | PUMP/USD ⭐ | 0.002635 | 74.29 | +0.19% | 12.94x | STRONG 92/100 | HIGH 60/100 | Watch |
| 7 | SOL/USD | 72.05 | 70.19 | +0.07% | 0.99x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | LIGHTER/USD | 2.812 | 69.79 | +0.97% | 0.58x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 9 | PEPE/USD | 3.504e-06 | 68.90 | +0.14% | 0.71x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.6636 | 67.47 | -0.12% | 2.73x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | FUN/USD | 0.01101 | 61.28 | +0.18% | 0.31x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 12 | TIA/USD | 0.3364 | 61.06 | +0.27% | 1.73x | STRONG 76/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 742.73 | 89.15 | +0.51% | 7.75x | 17342 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.05407 | 78.93 | +0.53% | 3.46x | 20831 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DRV/USD | 0.36128 | 78.31 | +0.18% | 2.55x | 2977 | STRONG 79/100 | HIGH 66/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.002635 | 78.21 | +0.19% | 12.94x | 2733 | STRONG 94/100 | HIGH 60/100 | Watch |
| 5 | TAO/USD | 184.348 | 71.80 | +0.54% | 2.02x | 6441 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, NIGHT/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
