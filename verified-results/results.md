# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T09:29:29.574555+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46390227284
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** edb8037a25dd94bda746e3738299162d79aa8dff (atomic ledger/results publication)
**Ledger generation:** 2426 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.44 | 73.093 | 59.446 | +0.85% | -0.27% | 2.57x | 3.0 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9886 | 57.512 | 61.668 | +1.17% | +0.10% | 0.53x | 3.0 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | AKT/USD | 0.4866 | 55.433 | 48.897 | +3.05% | -0.18% | 1.75x | 8.2 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | RE/USD | 0.21629 | 54.835 | 61.082 | +8.99% | -1.96% | 1.35x | 30.1 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | WEAK 37/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.0484 | 52.032 | 52.364 | +3.31% | -1.28% | 1.61x | 8.3 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.511e-06 | 50.138 | 49.909 | +1.15% | -0.28% | 1.16x | 2.8 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122584 | 49.914 | 48.307 | +0.47% | +0.09% | 1.12x | 2.6 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SPACE/USD | 0.005494 | 49.890 | 37.827 | +1.52% | +2.05% | 1.18x | 9.1 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 9 | AERO/USD | 0.3836 | 49.800 | 36.486 | +1.05% | -0.34% | 3.90x | 5.2 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.07622 | 45.128 | 61.095 | +5.48% | -1.82% | 0.31x | 23.6 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | WEAK 18/100 | EXTREME 97/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6413 | 34.939 | 42.009 | +1.68% | -0.17% | 0.38x | 4.7 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.1199 | 28.444 | 29.532 | +0.25% | +0.08% | 0.85x | 8.4 | 2026-11-30T09:29:21.895660+00:00 | Not calibrated | WEAK 34/100 | HIGH 67/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 61.668 | 2.9886 | +0.10% | 0.53x |
| 2 | USELESS/USD | 61.095 | 0.07622 | -1.82% | 0.31x |
| 3 | RE/USD | 61.082 | 0.21629 | -1.96% | 1.35x |
| 4 | HYPE/USD | 59.446 | 66.44 | -0.27% | 2.57x |
| 5 | SKY/USD | 52.364 | 0.0484 | -1.28% | 1.61x |
| 6 | PEPE/USD | 49.909 | 3.511e-06 | -0.28% | 1.16x |
| 7 | AKT/USD | 48.897 | 0.4866 | -0.18% | 1.75x |
| 8 | XLM/USD | 48.307 | 0.122584 | +0.09% | 1.12x |
| 9 | DOT/USD | 42.009 | 0.6413 | -0.17% | 0.38x |
| 10 | SPACE/USD | 37.827 | 0.005494 | +2.05% | 1.18x |
| 11 | AERO/USD | 36.486 | 0.3836 | -0.34% | 3.90x |
| 12 | PONS/USD | 29.532 | 0.1199 | +0.08% | 0.85x |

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

- Persisted scans: 2426; predictions: 21459; observations: 1469846.
- Matured sampled outcomes across 1/6/24/48h: 55339; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46390227284 · **Generation:** 2426 · **Legacy run:** 46390227284
**Main quote time:** 2026-11-30T09:29:29.574555+00:00 · **Legacy report time:** 2026-11-30T09:30:17.589868+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.44 | 73.09 | -0.27% | 2.57x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.9886 | 57.51 | +0.10% | 0.53x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 3 | AKT/USD | 0.4866 | 55.43 | -0.18% | 1.75x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 4 | RE/USD | 0.21629 | 54.83 | -1.96% | 1.35x | WEAK 37/100 | EXTREME 89/100 | Do nothing |
| 5 | SKY/USD | 0.0484 | 52.03 | -1.28% | 1.61x | MODERATE 46/100 | VERY_HIGH 70/100 | Do nothing |
| 6 | PEPE/USD | 3.511e-06 | 50.14 | -0.28% | 1.16x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD ⭐ | 0.122584 | 49.91 | +0.09% | 1.12x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | SPACE/USD | 0.005494 | 49.89 | +2.05% | 1.18x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 9 | AERO/USD | 0.3836 | 49.80 | -0.34% | 3.90x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 10 | USELESS/USD | 0.07622 | 45.13 | -1.82% | 0.31x | WEAK 18/100 | EXTREME 97/100 | Do nothing |
| 11 | DOT/USD | 0.6413 | 34.94 | -0.17% | 0.38x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | PONS/USD | 0.1199 | 28.44 | +0.08% | 0.85x | WEAK 34/100 | HIGH 67/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.42 | 67.32 | +0.17% | 3.85x | 22918 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD ⭐ | 0.122534 | 49.04 | +0.10% | 1.06x | 8480 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
