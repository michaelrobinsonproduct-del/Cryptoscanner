# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T17:12:13.072174+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49344068713
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b462732e5923550aa41fee445c39100489e11693 (atomic ledger/results publication)
**Ledger generation:** 4136 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7739 | 83.056 | 67.215 | +5.62% | +0.17% | 2.56x | 13.0 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 2 | TAO/USD | 153.7229 | 81.200 | 77.410 | +3.68% | +0.20% | 1.28x | 6.6 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 3 | BASED/USD | 0.04294 | 78.652 | 59.850 | +5.66% | +1.25% | 2.26x | 20.9 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.05 | 73.413 | 60.224 | +0.98% | +0.05% | 2.29x | 3.2 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SAPIEN/USD | 0.03963 | 73.002 | 66.964 | +10.18% | +1.37% | 0.92x | 20.1 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | MON/USD | 0.00743 | 66.248 | 72.356 | +9.91% | +0.27% | 0.25x | 27.0 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | MORPHO/USD | 1.34098 | 65.641 | 46.141 | +2.32% | +0.90% | 3.39x | 3.3 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ARB/USD | 0.101 | 63.947 | 46.462 | +2.33% | +0.50% | 5.26x | 9.9 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.277883 | 56.006 | 40.711 | +0.61% | +0.06% | 3.68x | 1.5 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | FIGHT/USD | 0.04084 | 54.361 | 57.596 | +7.99% | +0.12% | 0.62x | 41.5 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | WEAK 32/100 | EXTREME 97/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07037 | 50.720 | 36.146 | +0.34% | -0.09% | 4.16x | 1.4 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 12 | STRK/USD | 0.03897 | 41.799 | 39.429 | +1.46% | +1.80% | 0.34x | 18.0 | 2026-12-14T17:12:06.098575+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 77.410 | 153.7229 | +0.20% | 1.28x |
| 2 | MON/USD | 72.356 | 0.00743 | +0.27% | 0.25x |
| 3 | TRUMP/USD | 67.215 | 0.7739 | +0.17% | 2.56x |
| 4 | SAPIEN/USD | 66.964 | 0.03963 | +1.37% | 0.92x |
| 5 | HYPE/USD | 60.224 | 62.05 | +0.05% | 2.29x |
| 6 | BASED/USD | 59.850 | 0.04294 | +1.25% | 2.26x |
| 7 | FIGHT/USD | 57.596 | 0.04084 | +0.12% | 0.62x |
| 8 | ARB/USD | 46.462 | 0.101 | +0.50% | 5.26x |
| 9 | MORPHO/USD | 46.141 | 1.34098 | +0.90% | 3.39x |
| 10 | TRX/USD | 40.711 | 0.277883 | +0.06% | 3.68x |
| 11 | STRK/USD | 39.429 | 0.03897 | +1.80% | 0.34x |
| 12 | CC/USD | 36.146 | 0.07037 | -0.09% | 4.16x |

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

- Persisted scans: 4136; predictions: 39804; observations: 2502227.
- Matured sampled outcomes across 1/6/24/48h: 118172; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49344068713 · **Generation:** 4136 · **Legacy run:** 49344068713
**Main quote time:** 2026-12-14T17:12:13.072174+00:00 · **Legacy report time:** 2026-12-14T17:12:35.085002+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7739 | 83.06 | +0.17% | 2.56x | STRONG 92/100 | HIGH 66/100 | Watch |
| 2 | TAO/USD ⭐ | 153.7229 | 81.20 | +0.20% | 1.28x | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | BASED/USD ⭐ | 0.04294 | 78.65 | +1.25% | 2.26x | STRONG 94/100 | VERY_HIGH 79/100 | Watch |
| 4 | HYPE/USD | 62.05 | 73.41 | +0.05% | 2.29x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | SAPIEN/USD | 0.03963 | 73.00 | +1.37% | 0.92x | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 6 | MON/USD | 0.00743 | 66.25 | +0.27% | 0.25x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 7 | MORPHO/USD ⭐ | 1.34098 | 65.64 | +0.90% | 3.39x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 8 | ARB/USD | 0.101 | 63.95 | +0.50% | 5.26x | STRONG 87/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.277883 | 56.01 | +0.06% | 3.68x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | FIGHT/USD | 0.04084 | 54.36 | +0.12% | 0.62x | WEAK 32/100 | EXTREME 97/100 | Do nothing |
| 11 | CC/USD | 0.07037 | 50.72 | -0.09% | 4.16x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 12 | STRK/USD | 0.03897 | 41.80 | +1.80% | 0.34x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 153.7413 | 87.27 | +0.20% | 1.28x | 8967 | STRONG 79/100 | HIGH 55/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7739 | 79.35 | +0.17% | 2.56x | 3575 | STRONG 90/100 | HIGH 66/100 | Watch |
| 3 | BASED/USD ⭐ | 0.04294 | 63.00 | +1.25% | 2.26x | 698 | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 4 | MORPHO/USD ⭐ | 1.33958 | 60.85 | +0.90% | 3.39x | 2209 | STRONG 95/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, TAO/USD, BASED/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
