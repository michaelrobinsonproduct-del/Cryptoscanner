# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T14:19:26.087157+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49560345310
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6e9d5271b39b9a51ed717bcc5b6725d01c9ea81 (atomic ledger/results publication)
**Ledger generation:** 4254 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09711 | 96.229 | 95.358 | +6.71% | -1.14% | 1.66x | 9.3 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Watch | WATCH |
| 2 | QNT/USD | 116.17 | 84.731 | 70.552 | +4.48% | -0.16% | 3.24x | 16.4 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 3 | CC/USD | 0.07437 | 73.235 | 75.856 | +6.32% | -0.21% | 0.85x | 13.5 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ADA/USD | 0.121983 | 69.683 | 69.105 | +3.64% | -0.81% | 1.46x | 8.0 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03592 | 69.263 | 77.655 | +4.39% | -1.05% | 0.69x | 5.6 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1476 | 67.377 | 65.881 | +10.07% | -0.68% | 1.49x | 20.3 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 44/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | TAO/USD | 148.7862 | 66.191 | 70.718 | +3.08% | -0.59% | 0.84x | 11.7 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.5622 | 63.726 | 72.014 | +7.42% | -0.98% | 0.66x | 18.2 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | INJ/USD | 4.793 | 58.875 | 65.047 | +3.68% | -1.08% | 0.92x | 6.3 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5497 | 57.353 | 45.429 | +1.57% | -0.62% | 3.82x | 1.8 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 11 | HYPE/USD | 61.7 | 55.523 | 62.341 | +1.28% | -0.52% | 0.58x | 3.2 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1391.39 | 54.678 | 58.926 | +0.57% | -0.81% | 0.98x | 0.1 | 2026-12-15T14:19:17.389127+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.358 | 0.09711 | -1.14% | 1.66x |
| 2 | NIGHT/USD | 77.655 | 0.03592 | -1.05% | 0.69x |
| 3 | CC/USD | 75.856 | 0.07437 | -0.21% | 0.85x |
| 4 | PEARL/USD | 72.014 | 1.5622 | -0.98% | 0.66x |
| 5 | TAO/USD | 70.718 | 148.7862 | -0.59% | 0.84x |
| 6 | QNT/USD | 70.552 | 116.17 | -0.16% | 3.24x |
| 7 | ADA/USD | 69.105 | 0.121983 | -0.81% | 1.46x |
| 8 | PONS/USD | 65.881 | 0.1476 | -0.68% | 1.49x |
| 9 | INJ/USD | 65.047 | 4.793 | -1.08% | 0.92x |
| 10 | HYPE/USD | 62.341 | 61.7 | -0.52% | 0.58x |
| 11 | ETH/USD | 58.926 | 1391.39 | -0.81% | 0.98x |
| 12 | DOT/USD | 45.429 | 0.5497 | -0.62% | 3.82x |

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

- Persisted scans: 4254; predictions: 40960; observations: 2572910.
- Matured sampled outcomes across 1/6/24/48h: 121733; gap abstentions: 37541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49560345310 · **Generation:** 4254 · **Legacy run:** 49560345310
**Main quote time:** 2026-12-15T14:19:26.087157+00:00 · **Legacy report time:** 2026-12-15T14:19:58.308280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09711 | 96.23 | -1.14% | 1.66x | MODERATE 68/100 | HIGH 65/100 | Watch |
| 2 | QNT/USD | 116.17 | 84.73 | -0.16% | 3.24x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | CC/USD | 0.07437 | 73.23 | -0.21% | 0.85x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 4 | ADA/USD | 0.121983 | 69.68 | -0.81% | 1.46x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.03592 | 69.26 | -1.05% | 0.69x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 6 | PONS/USD | 0.1476 | 67.38 | -0.68% | 1.49x | WEAK 44/100 | EXTREME 85/100 | Do nothing |
| 7 | TAO/USD | 148.7862 | 66.19 | -0.59% | 0.84x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | PEARL/USD | 1.5622 | 63.73 | -0.98% | 0.66x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 9 | INJ/USD | 4.793 | 58.87 | -1.08% | 0.92x | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | DOT/USD | 0.5497 | 57.35 | -0.62% | 3.82x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 11 | HYPE/USD | 61.7 | 55.52 | -0.52% | 0.58x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ETH/USD | 1391.39 | 54.68 | -0.81% | 0.98x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.0857 | 75.78 | +0.58% | 1.30x | 2908 | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
