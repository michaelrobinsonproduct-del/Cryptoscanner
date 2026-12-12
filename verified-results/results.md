# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T20:11:07.330402+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49019995257
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b759cbdcc236b8f0a77ec9057a78985d97f4ccbf (atomic ledger/results publication)
**Ledger generation:** 3934 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.82729 | 78.981 | 79.992 | +7.72% | +0.00% | 0.90x | 18.9 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 2 | SENT/USD | 0.026804 | 74.476 | 55.284 | +3.75% | +0.84% | 9.69x | 3.7 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.78118 | 73.148 | 61.347 | +0.92% | +0.07% | 2.14x | 0.1 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 47738.7 | 71.895 | 67.011 | +1.72% | -0.07% | 1.52x | 0.0 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 39.69 | 69.349 | 72.389 | +2.66% | -0.18% | 0.78x | 2.5 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TAO/USD | 148.2465 | 63.434 | 47.602 | +1.04% | +0.17% | 5.18x | 5.9 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | JUP/USD | 0.20394 | 58.716 | 58.269 | +4.42% | +0.26% | 0.92x | 11.3 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ZEC/USD | 722.56 | 57.564 | 59.657 | +0.78% | -0.39% | 0.99x | 1.7 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1462.68 | 55.110 | 61.672 | +0.96% | -0.05% | 0.37x | 0.1 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 57.53 | 49.124 | 57.063 | +0.42% | -0.17% | 0.29x | 1.7 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.272637 | 47.526 | 49.195 | +1.86% | +0.03% | 0.82x | 0.9 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 12 | AAVE/USD | 89.51 | 45.555 | 43.702 | +1.20% | -0.50% | 1.44x | 5.6 | 2026-12-12T20:11:01.278440+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 79.992 | 0.82729 | +0.00% | 0.90x |
| 2 | LTC/USD | 72.389 | 39.69 | -0.18% | 0.78x |
| 3 | XBT/USD | 67.011 | 47738.7 | -0.07% | 1.52x |
| 4 | ETH/USD | 61.672 | 1462.68 | -0.05% | 0.37x |
| 5 | XRP/USD | 61.347 | 0.78118 | +0.07% | 2.14x |
| 6 | ZEC/USD | 59.657 | 722.56 | -0.39% | 0.99x |
| 7 | JUP/USD | 58.269 | 0.20394 | +0.26% | 0.92x |
| 8 | SOL/USD | 57.063 | 57.53 | -0.17% | 0.29x |
| 9 | SENT/USD | 55.284 | 0.026804 | +0.84% | 9.69x |
| 10 | TRX/USD | 49.195 | 0.272637 | +0.03% | 0.82x |
| 11 | TAO/USD | 47.602 | 148.2465 | +0.17% | 5.18x |
| 12 | AAVE/USD | 43.702 | 89.51 | -0.50% | 1.44x |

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

- Persisted scans: 3934; predictions: 37445; observations: 2380624.
- Matured sampled outcomes across 1/6/24/48h: 108903; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 866 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49019995257 · **Generation:** 3934 · **Legacy run:** 49019995257
**Main quote time:** 2026-12-12T20:11:07.330402+00:00 · **Legacy report time:** 2026-12-12T20:12:00.014126+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.82729 | 78.98 | +0.00% | 0.90x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 2 | SENT/USD ⭐ | 0.026804 | 74.48 | +0.84% | 9.69x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.78118 | 73.15 | +0.07% | 2.14x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 47738.7 | 71.90 | -0.07% | 1.52x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 39.69 | 69.35 | -0.18% | 0.78x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | TAO/USD | 148.2465 | 63.43 | +0.17% | 5.18x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | JUP/USD | 0.20394 | 58.72 | +0.26% | 0.92x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 8 | ZEC/USD | 722.56 | 57.56 | -0.39% | 0.99x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | ETH/USD | 1462.68 | 55.11 | -0.05% | 0.37x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 57.53 | 49.12 | -0.17% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.272637 | 47.53 | +0.03% | 0.82x | WEAK 44/100 | HIGH 67/100 | Watch |
| 12 | AAVE/USD | 89.51 | 45.55 | -0.50% | 1.44x | WEAK 43/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.026794 | 91.88 | +0.84% | 9.69x | 4366 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.7815 | 67.00 | +0.07% | 2.14x | 16356 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | SYRUP/USD | 0.06948 | 66.23 | +0.44% | 5.55x | 1701 | STRONG 78/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** SENT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
