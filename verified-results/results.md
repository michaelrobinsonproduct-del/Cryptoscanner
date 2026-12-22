# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T17:35:16.268679+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51123450869
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1dc5db5676293d9065a979186dd1ce3c0aacb63a (atomic ledger/results publication)
**Ledger generation:** 5047 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10464 | 111.129 | 95.220 | +8.56% | +0.18% | 4.62x | 9.6 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.0854 | 97.355 | 83.305 | +6.40% | +0.38% | 2.22x | 8.2 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TRX/USD | 0.278154 | 64.816 | 49.698 | +0.25% | +0.02% | 26.86x | 0.4 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72791 | 60.988 | 60.845 | +3.33% | -0.23% | 1.13x | 11.5 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4337 | 51.847 | 40.448 | +1.03% | -0.72% | 2.69x | 5.6 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.14864 | 50.647 | 54.835 | +0.65% | +0.47% | 0.35x | 9.4 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.097124 | 49.655 | 32.265 | +1.69% | +0.48% | 2.77x | 25.8 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | DCR/USD | 7.452 | 44.558 | 38.152 | +2.08% | -0.25% | 1.77x | 14.8 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | W/USD | 0.006195 | 23.621 | 31.349 | +1.19% | +0.03% | 0.21x | 16.1 | 2026-12-22T17:35:09.071735+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.220 | 0.10464 | +0.18% | 4.62x |
| 2 | CC/USD | 83.305 | 0.0854 | +0.38% | 2.22x |
| 3 | DGAI/USD | 60.845 | 0.72791 | -0.23% | 1.13x |
| 4 | ONDO/USD | 54.835 | 0.14864 | +0.47% | 0.35x |
| 5 | TRX/USD | 49.698 | 0.278154 | +0.02% | 26.86x |
| 6 | PEARL/USD | 40.448 | 1.4337 | -0.72% | 2.69x |
| 7 | DCR/USD | 38.152 | 7.452 | -0.25% | 1.77x |
| 8 | CAP/USD | 32.265 | 0.097124 | +0.48% | 2.77x |
| 9 | W/USD | 31.349 | 0.006195 | +0.03% | 0.21x |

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

- Persisted scans: 5047; predictions: 49201; observations: 3048718.
- Matured sampled outcomes across 1/6/24/48h: 143830; gap abstentions: 49089. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51123450869 · **Generation:** 5047 · **Legacy run:** 51123450869
**Main quote time:** 2026-12-22T17:35:16.268679+00:00 · **Legacy report time:** 2026-12-22T17:36:12.591482+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10464 | 111.13 | +0.18% | 4.62x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.0854 | 97.35 | +0.38% | 2.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRX/USD | 0.278154 | 64.82 | +0.02% | 26.86x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD | 0.72791 | 60.99 | -0.23% | 1.13x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 5 | PEARL/USD | 1.4337 | 51.85 | -0.72% | 2.69x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | ONDO/USD | 0.14864 | 50.65 | +0.47% | 0.35x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD ⭐ | 0.097124 | 49.65 | +0.48% | 2.77x | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 8 | DCR/USD | 7.452 | 44.56 | -0.25% | 1.77x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |
| 9 | W/USD | 0.006195 | 23.62 | +0.03% | 0.21x | WEAK 27/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10464 | 93.55 | +0.18% | 4.62x | 13860 | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.08522 | 84.43 | +0.38% | 2.22x | 8525 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.097113 | 55.51 | +0.48% | 2.77x | 5320 | STRONG 93/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, CC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
