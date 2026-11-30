# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T18:35:12.834201+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46484872442
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8004cb152f4877d95abe17e8e3fb2482954a3d25 (atomic ledger/results publication)
**Ledger generation:** 2479 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.756 | 88.412 | 68.923 | +6.63% | +0.90% | 2.61x | 23.8 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ZEC/USD | 769.85 | 62.481 | 70.135 | +2.59% | -0.82% | 0.64x | 6.0 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | BEAM/USD | 0.003315 | 59.598 | 62.600 | +9.62% | +0.82% | 0.29x | 27.5 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.049 | 57.394 | 63.904 | +4.59% | -0.55% | 0.62x | 8.2 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | 2Z/USD | 0.01734 | 57.123 | 62.292 | +10.59% | +0.29% | 0.34x | 28.9 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | DOT/USD | 0.6407 | 53.659 | 40.989 | +1.59% | -0.47% | 3.23x | 6.2 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0577063 | 53.605 | 56.490 | +0.47% | -0.49% | 0.95x | 0.8 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | SPACE/USD | 0.005626 | 52.232 | 54.828 | +3.95% | +0.29% | 0.60x | 8.9 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | WIF/USD | 0.1373 | 46.365 | 31.373 | +0.59% | +0.29% | 2.35x | 7.3 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 10 | BAT/USD | 0.07379 | 37.155 | 29.952 | +0.35% | -0.18% | 1.81x | 6.8 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | AKE/USD | 0.00093992 | 34.154 | 19.084 | +0.55% | +0.01% | 5.59x | 37.8 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | CAP/USD | 0.092588 | 31.155 | 39.413 | +1.45% | -0.80% | 0.57x | 6.2 | 2026-11-30T18:35:04.871452+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 70.135 | 769.85 | -0.82% | 0.64x |
| 2 | TRUMP/USD | 68.923 | 0.756 | +0.90% | 2.61x |
| 3 | SKY/USD | 63.904 | 0.049 | -0.55% | 0.62x |
| 4 | BEAM/USD | 62.600 | 0.003315 | +0.82% | 0.29x |
| 5 | 2Z/USD | 62.292 | 0.01734 | +0.29% | 0.34x |
| 6 | XDG/USD | 56.490 | 0.0577063 | -0.49% | 0.95x |
| 7 | SPACE/USD | 54.828 | 0.005626 | +0.29% | 0.60x |
| 8 | DOT/USD | 40.989 | 0.6407 | -0.47% | 3.23x |
| 9 | CAP/USD | 39.413 | 0.092588 | -0.80% | 0.57x |
| 10 | WIF/USD | 31.373 | 0.1373 | +0.29% | 2.35x |
| 11 | BAT/USD | 29.952 | 0.07379 | -0.18% | 1.81x |
| 12 | AKE/USD | 19.084 | 0.00093992 | +0.01% | 5.59x |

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

- Persisted scans: 2479; predictions: 22087; observations: 1502138.
- Matured sampled outcomes across 1/6/24/48h: 57368; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46484872442 · **Generation:** 2479 · **Legacy run:** 46484872442
**Main quote time:** 2026-11-30T18:35:12.834201+00:00 · **Legacy report time:** 2026-11-30T18:36:01.887707+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.756 | 88.41 | +0.90% | 2.61x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 2 | ZEC/USD | 769.85 | 62.48 | -0.82% | 0.64x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 3 | BEAM/USD | 0.003315 | 59.60 | +0.82% | 0.29x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 4 | SKY/USD | 0.049 | 57.39 | -0.55% | 0.62x | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | 2Z/USD | 0.01734 | 57.12 | +0.29% | 0.34x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 6 | DOT/USD | 0.6407 | 53.66 | -0.47% | 3.23x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 7 | XDG/USD | 0.0577063 | 53.60 | -0.49% | 0.95x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | SPACE/USD | 0.005626 | 52.23 | +0.29% | 0.60x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 9 | WIF/USD | 0.1373 | 46.37 | +0.29% | 2.35x | STRONG 78/100 | HIGH 67/100 | Watch |
| 10 | BAT/USD | 0.07379 | 37.15 | -0.18% | 1.81x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 11 | AKE/USD | 0.00093992 | 34.15 | +0.01% | 5.59x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 12 | CAP/USD | 0.092588 | 31.16 | -0.80% | 0.57x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7556 | 82.63 | +0.90% | 2.61x | 4363 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
