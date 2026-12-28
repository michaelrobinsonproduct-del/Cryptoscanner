# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T21:58:18.004733+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52393673544
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 68a941da7eb8e0faf1351f349b7959c74b11c7af (atomic ledger/results publication)
**Ledger generation:** 5716 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LAPTOP/USD | 0.01079 | 72.948 | 70.203 | +6.31% | -1.12% | 1.83x | 9.3 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10563 | 67.843 | 59.663 | +3.35% | +0.35% | 1.64x | 10.4 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0401 | 65.212 | 57.847 | +2.35% | +0.40% | 1.54x | 2.5 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.761 | 62.532 | 55.950 | +3.98% | +1.00% | 1.16x | 9.2 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003469 | 61.947 | 69.281 | +3.68% | +0.12% | 0.21x | 8.7 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MON/USD | 0.00924 | 57.610 | 70.410 | +5.24% | -1.18% | 0.31x | 10.8 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 803.08 | 54.012 | 60.860 | +1.01% | -0.35% | 0.49x | 2.4 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.72064 | 47.062 | 45.387 | +1.08% | +0.32% | 1.01x | 11.5 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.3741 | 42.374 | 48.053 | +2.23% | -0.01% | 0.44x | 7.3 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | JTO/USD | 0.16522 | 37.715 | 41.097 | +2.15% | +0.21% | 0.56x | 9.6 | 2026-12-28T21:58:12.136435+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.410 | 0.00924 | -1.18% | 0.31x |
| 2 | LAPTOP/USD | 70.203 | 0.01079 | -1.12% | 1.83x |
| 3 | PUMP/USD | 69.281 | 0.003469 | +0.12% | 0.21x |
| 4 | ZEC/USD | 60.860 | 803.08 | -0.35% | 0.49x |
| 5 | ALGO/USD | 59.663 | 0.10563 | +0.35% | 1.64x |
| 6 | NIGHT/USD | 57.847 | 0.0401 | +0.40% | 1.54x |
| 7 | TRUMP/USD | 55.950 | 0.761 | +1.00% | 1.16x |
| 8 | PEARL/USD | 48.053 | 1.3741 | -0.01% | 0.44x |
| 9 | DGAI/USD | 45.387 | 0.72064 | +0.32% | 1.01x |
| 10 | JTO/USD | 41.097 | 0.16522 | +0.21% | 0.56x |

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

- Persisted scans: 5716; predictions: 54767; observations: 3451808.
- Matured sampled outcomes across 1/6/24/48h: 167229; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52393673544 · **Generation:** 5716 · **Legacy run:** 52393673544
**Main quote time:** 2026-12-28T21:58:18.004733+00:00 · **Legacy report time:** 2026-12-28T21:58:53.780621+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LAPTOP/USD | 0.01079 | 72.95 | -1.12% | 1.83x | MODERATE 56/100 | VERY_HIGH 77/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10563 | 67.84 | +0.35% | 1.64x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.0401 | 65.21 | +0.40% | 1.54x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD ⭐ | 0.761 | 62.53 | +1.00% | 1.16x | STRONG 76/100 | HIGH 67/100 | Watch |
| 5 | PUMP/USD | 0.003469 | 61.95 | +0.12% | 0.21x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | MON/USD | 0.00924 | 57.61 | -1.18% | 0.31x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 7 | ZEC/USD | 803.08 | 54.01 | -0.35% | 0.49x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DGAI/USD ⭐ | 0.72064 | 47.06 | +0.32% | 1.01x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 9 | PEARL/USD | 1.3741 | 42.37 | -0.01% | 0.44x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | JTO/USD | 0.16522 | 37.72 | +0.21% | 0.56x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10563 | 72.65 | +0.35% | 1.64x | 6027 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.0401 | 71.13 | +0.40% | 1.54x | 28327 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.7604 | 68.05 | +1.00% | 1.16x | 1928 | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.72082 | 44.45 | +0.32% | 1.01x | 42035 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, NIGHT/USD, TRUMP/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
