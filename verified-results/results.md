# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T05:32:43.978415+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50585760883
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7102a2204bb630fa6da335d8e4feaf06d3ced73c (atomic ledger/results publication)
**Ledger generation:** 4752 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.2709 | 77.513 | 60.563 | +6.12% | +2.08% | 1.66x | 30.0 | 2026-12-20T05:32:39.474853+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | VVV/USD | 29.478 | 75.362 | 66.459 | +3.16% | -0.06% | 1.92x | 7.5 | 2026-12-20T05:32:39.474853+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04605 | 47.954 | 54.219 | +3.53% | +0.07% | 0.34x | 19.6 | 2026-12-20T05:32:39.474853+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4751 | 41.046 | 32.631 | +0.86% | -0.38% | 2.03x | 19.1 | 2026-12-20T05:32:39.474853+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1135 | 38.316 | 45.830 | +2.90% | -0.70% | 0.60x | 17.6 | 2026-12-20T05:32:39.474853+00:00 | Not calibrated | WEAK 19/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1554 | 35.278 | 32.157 | +1.04% | +0.52% | 1.05x | 12.9 | 2026-12-20T05:32:39.474853+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 66.459 | 29.478 | -0.06% | 1.92x |
| 2 | RIVER/USD | 60.563 | 1.2709 | +2.08% | 1.66x |
| 3 | STRK/USD | 54.219 | 0.04605 | +0.07% | 0.34x |
| 4 | ARB/USD | 45.830 | 0.1135 | -0.70% | 0.60x |
| 5 | PEARL/USD | 32.631 | 1.4751 | -0.38% | 2.03x |
| 6 | PONS/USD | 32.157 | 0.1554 | +0.52% | 1.05x |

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

- Persisted scans: 4752; predictions: 46749; observations: 2871415.
- Matured sampled outcomes across 1/6/24/48h: 138060; gap abstentions: 45373. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50585760883 · **Generation:** 4752 · **Legacy run:** 50585760883
**Main quote time:** 2026-12-20T05:32:43.978415+00:00 · **Legacy report time:** 2026-12-20T05:33:15.178106+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2709 | 77.51 | +2.08% | 1.66x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD | 29.478 | 75.36 | -0.06% | 1.92x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD | 0.04605 | 47.95 | +0.07% | 0.34x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | PEARL/USD | 1.4751 | 41.05 | -0.38% | 2.03x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 5 | ARB/USD | 0.1135 | 38.32 | -0.70% | 0.60x | WEAK 19/100 | EXTREME 87/100 | Do nothing |
| 6 | PONS/USD ⭐ | 0.1554 | 35.28 | +0.52% | 1.05x | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.268 | 80.47 | +2.08% | 1.66x | 2974 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 2 | PONS/USD ⭐ | 0.1556 | 40.70 | +0.52% | 1.05x | 4424 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** RIVER/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
