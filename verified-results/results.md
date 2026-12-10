# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T20:35:27.841312+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48640553333
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3ff3f8ced80219638c9bf7e529c6516b0cf0ded0 (atomic ledger/results publication)
**Ledger generation:** 3717 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05198 | 84.091 | 67.257 | +6.87% | +0.37% | 6.38x | 21.2 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09804 | 73.702 | 75.972 | +4.22% | +0.28% | 0.63x | 9.2 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.2997 | 62.976 | 67.717 | +5.83% | +0.23% | 0.41x | 16.7 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | FET/USD | 0.0894 | 61.498 | 51.033 | +2.88% | +0.00% | 2.05x | 22.4 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 5 | LTC/USD | 36.2 | 53.981 | 58.085 | +0.84% | +0.36% | 0.41x | 5.5 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4548 | 34.718 | 38.960 | +1.13% | -0.53% | 0.84x | 2.8 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.29789 | 25.684 | 34.324 | +1.19% | -0.30% | 0.29x | 10.9 | 2026-12-10T20:35:21.291013+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 75.972 | 0.09804 | +0.28% | 0.63x |
| 2 | GRASS/USD | 67.717 | 0.2997 | +0.23% | 0.41x |
| 3 | APE/USD | 67.257 | 0.05198 | +0.37% | 6.38x |
| 4 | LTC/USD | 58.085 | 36.2 | +0.36% | 0.41x |
| 5 | FET/USD | 51.033 | 0.0894 | +0.00% | 2.05x |
| 6 | PEARL/USD | 38.960 | 1.4548 | -0.53% | 0.84x |
| 7 | MORPHO/USD | 34.324 | 1.29789 | -0.30% | 0.29x |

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

- Persisted scans: 3717; predictions: 34970; observations: 2250731.
- Matured sampled outcomes across 1/6/24/48h: 98886; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48640553333 · **Generation:** 3717 · **Legacy run:** 48640553333
**Main quote time:** 2026-12-10T20:35:27.841312+00:00 · **Legacy report time:** 2026-12-10T20:36:10.720606+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05198 | 84.09 | +0.37% | 6.38x | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD | 0.09804 | 73.70 | +0.28% | 0.63x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | GRASS/USD | 0.2997 | 62.98 | +0.23% | 0.41x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 4 | FET/USD | 0.0894 | 61.50 | +0.00% | 2.05x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 5 | LTC/USD | 36.2 | 53.98 | +0.36% | 0.41x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEARL/USD | 1.4548 | 34.72 | -0.53% | 0.84x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | MORPHO/USD | 1.29789 | 25.68 | -0.30% | 0.29x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05206 | 80.80 | +0.37% | 6.38x | 7035 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
