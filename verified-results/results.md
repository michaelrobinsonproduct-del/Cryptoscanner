# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T18:37:11.051534+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52359323741
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0b0f43f252d797b3c886c879aa053ca475bf81e0 (atomic ledger/results publication)
**Ledger generation:** 5698 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.158 | 95.462 | 95.451 | +9.23% | +1.26% | 0.37x | 9.1 | 2026-12-28T18:37:07.093276+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.02073 | 85.089 | 54.921 | +7.46% | +3.46% | 2.29x | 44.0 | 2026-12-28T18:37:07.093276+00:00 | Not calibrated | STRONG 83/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | RIVER/USD | 1.4217 | 61.642 | 65.244 | +6.81% | +0.24% | 0.52x | 24.7 | 2026-12-28T18:37:07.093276+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10377 | 38.840 | 48.127 | +1.53% | -0.28% | 0.21x | 9.6 | 2026-12-28T18:37:07.093276+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.7179 | 37.958 | 36.706 | +0.70% | +0.50% | 0.87x | 23.3 | 2026-12-28T18:37:07.093276+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | MON/USD | 0.00885 | 30.497 | 36.224 | +0.80% | -2.10% | 1.48x | 11.3 | 2026-12-28T18:37:07.093276+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.451 | 35.158 | +1.26% | 0.37x |
| 2 | RIVER/USD | 65.244 | 1.4217 | +0.24% | 0.52x |
| 3 | FIGHT/USD | 54.921 | 0.02073 | +3.46% | 2.29x |
| 4 | ALGO/USD | 48.127 | 0.10377 | -0.28% | 0.21x |
| 5 | DGAI/USD | 36.706 | 0.7179 | +0.50% | 0.87x |
| 6 | MON/USD | 36.224 | 0.00885 | -2.10% | 1.48x |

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

- Persisted scans: 5698; predictions: 54633; observations: 3440920.
- Matured sampled outcomes across 1/6/24/48h: 166805; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52359323741 · **Generation:** 5698 · **Legacy run:** 52359323741
**Main quote time:** 2026-12-28T18:37:11.051534+00:00 · **Legacy report time:** 2026-12-28T18:37:40.411641+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.158 | 95.46 | +1.26% | 0.37x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | FIGHT/USD ⭐ | 0.02073 | 85.09 | +3.46% | 2.29x | STRONG 93/100 | EXTREME 92/100 | Do nothing |
| 3 | RIVER/USD | 1.4217 | 61.64 | +0.24% | 0.52x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 4 | ALGO/USD | 0.10377 | 38.84 | -0.28% | 0.21x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | DGAI/USD | 0.7179 | 37.96 | +0.50% | 0.87x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 6 | MON/USD | 0.00885 | 30.50 | -2.10% | 1.48x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02073 | 73.84 | +3.46% | 2.29x | 1385 | STRONG 92/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
