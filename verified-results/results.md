# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T06:02:26.143885+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50588292850
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b63b3374e9f1823ff3dcee5f42831d7184a8d4a7 (atomic ledger/results publication)
**Ledger generation:** 4754 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04799 | 90.874 | 77.461 | +7.89% | +2.74% | 0.97x | 14.6 | 2026-12-20T06:02:21.011449+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.2833 | 77.356 | 56.142 | +7.16% | +1.24% | 3.37x | 43.3 | 2026-12-20T06:02:21.011449+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | VVV/USD | 29.679 | 67.263 | 71.071 | +3.86% | +0.01% | 0.61x | 8.4 | 2026-12-20T06:02:21.011449+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | MORPHO/USD | 1.73545 | 53.948 | 34.690 | +1.16% | +0.85% | 4.96x | 11.8 | 2026-12-20T06:02:21.011449+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1585 | 47.780 | 46.398 | +3.06% | +0.57% | 0.85x | 12.6 | 2026-12-20T06:02:21.011449+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | VET/USD | 0.004694 | 14.600 | 29.901 | +2.89% | -2.88% | 0.91x | 42.8 | 2026-12-20T06:02:21.011449+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 77.461 | 0.04799 | +2.74% | 0.97x |
| 2 | VVV/USD | 71.071 | 29.679 | +0.01% | 0.61x |
| 3 | RIVER/USD | 56.142 | 1.2833 | +1.24% | 3.37x |
| 4 | PONS/USD | 46.398 | 0.1585 | +0.57% | 0.85x |
| 5 | MORPHO/USD | 34.690 | 1.73545 | +0.85% | 4.96x |
| 6 | VET/USD | 29.901 | 0.004694 | -2.88% | 0.91x |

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

- Persisted scans: 4754; predictions: 46763; observations: 2872619.
- Matured sampled outcomes across 1/6/24/48h: 138125; gap abstentions: 45396. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50588292850 · **Generation:** 4754 · **Legacy run:** 50588292850
**Main quote time:** 2026-12-20T06:02:26.143885+00:00 · **Legacy report time:** 2026-12-20T06:03:06.093916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04799 | 90.87 | +2.74% | 0.97x | STRONG 70/100 | HIGH 68/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.2833 | 77.36 | +1.24% | 3.37x | STRONG 89/100 | VERY_HIGH 82/100 | Watch |
| 3 | VVV/USD | 29.679 | 67.26 | +0.01% | 0.61x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 4 | MORPHO/USD ⭐ | 1.73545 | 53.95 | +0.85% | 4.96x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 5 | PONS/USD | 0.1585 | 47.78 | +0.57% | 0.85x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 6 | VET/USD | 0.004694 | 14.60 | -2.88% | 0.91x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2749 | 83.40 | +1.24% | 3.37x | 3075 | STRONG 92/100 | VERY_HIGH 82/100 | Watch |
| 2 | MORPHO/USD ⭐ | 1.73545 | 47.93 | +0.85% | 4.96x | 2803 | STRONG 84/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** RIVER/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
