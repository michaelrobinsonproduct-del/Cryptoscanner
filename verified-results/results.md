# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T00:17:10.798679+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49427198493
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 554be52da845f4937ad3eb51c5939977db653900 (atomic ledger/results publication)
**Ledger generation:** 4178 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00735 | 60.378 | 41.956 | +1.10% | +1.24% | 2.22x | 13.6 | 2026-12-15T00:17:08.184240+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 39.71 | 56.721 | 55.508 | +0.25% | +0.51% | 0.87x | 2.5 | 2026-12-15T00:17:08.184240+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XAUT/USD | 3656.9 | 29.359 | 33.754 | +0.27% | +0.16% | 0.48x | 0.3 | 2026-12-15T00:17:08.184240+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.83295 | 29.163 | 26.543 | +0.35% | +0.51% | 1.01x | 41.7 | 2026-12-15T00:17:08.184240+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 84/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 55.508 | 39.71 | +0.51% | 0.87x |
| 2 | MON/USD | 41.956 | 0.00735 | +1.24% | 2.22x |
| 3 | XAUT/USD | 33.754 | 3656.9 | +0.16% | 0.48x |
| 4 | DGAI/USD | 26.543 | 0.83295 | +0.51% | 1.01x |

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

- Persisted scans: 4178; predictions: 40142; observations: 2527502.
- Matured sampled outcomes across 1/6/24/48h: 119765; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49427198493 · **Generation:** 4178 · **Legacy run:** 49427198493
**Main quote time:** 2026-12-15T00:17:10.798679+00:00 · **Legacy report time:** 2026-12-15T00:17:30.294352+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00735 | 60.38 | +1.24% | 2.22x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD | 39.71 | 56.72 | +0.51% | 0.87x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | XAUT/USD | 3656.9 | 29.36 | +0.16% | 0.48x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.83295 | 29.16 | +0.51% | 1.01x | MODERATE 45/100 | VERY_HIGH 84/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00735 | 50.45 | +1.24% | 2.22x | 6588 | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.83488 | 39.56 | +0.51% | 1.01x | 38719 | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 3 | ENA/USD | 0.0997 | 35.71 | +0.71% | 1.36x | 3306 | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | POL/USD | 0.05825 | 23.46 | +0.53% | 1.57x | 1850 | MODERATE 57/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
