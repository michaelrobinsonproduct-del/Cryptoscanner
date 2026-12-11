# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T23:15:26.669744+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48895411240
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e1a287ea98143ae22e47b3f1630a6fcede1fbee (atomic ledger/results publication)
**Ledger generation:** 3842 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.67 | 92.542 | 97.414 | +7.33% | -0.46% | 0.74x | 5.2 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XLM/USD | 0.123138 | 85.458 | 86.368 | +4.98% | +0.10% | 0.86x | 4.6 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10201 | 85.148 | 90.584 | +5.64% | +0.69% | 0.11x | 7.9 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02541 | 75.275 | 70.291 | +7.94% | -0.04% | 1.52x | 15.8 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | SUI/USD | 0.576 | 72.251 | 60.050 | +1.02% | +0.12% | 2.16x | 1.7 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | BCH/USD | 189.4 | 68.792 | 62.850 | +4.22% | -0.58% | 1.89x | 7.9 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PAXG/USD | 3702.43 | 66.704 | 51.704 | +1.48% | +0.00% | 4.32x | 0.0 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SENT/USD | 0.025689 | 65.159 | 71.914 | +10.68% | +0.08% | 0.29x | 8.2 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0473162 | 62.961 | 55.129 | +0.90% | +0.29% | 1.64x | 0.1 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ADA/USD | 0.124964 | 62.153 | 46.584 | +0.55% | +0.11% | 3.57x | 6.2 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 145.6819 | 59.773 | 54.566 | +0.70% | +0.27% | 1.39x | 5.4 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TON/USD | 0.782 | 57.399 | 62.210 | +5.25% | -0.13% | 0.58x | 12.8 | 2026-12-11T23:15:20.313115+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.414 | 38.67 | -0.46% | 0.74x |
| 2 | ALGO/USD | 90.584 | 0.10201 | +0.69% | 0.11x |
| 3 | XLM/USD | 86.368 | 0.123138 | +0.10% | 0.86x |
| 4 | SENT/USD | 71.914 | 0.025689 | +0.08% | 0.29x |
| 5 | XPL/USD | 70.291 | 0.02541 | -0.04% | 1.52x |
| 6 | BCH/USD | 62.850 | 189.4 | -0.58% | 1.89x |
| 7 | TON/USD | 62.210 | 0.782 | -0.13% | 0.58x |
| 8 | SUI/USD | 60.050 | 0.576 | +0.12% | 2.16x |
| 9 | XDG/USD | 55.129 | 0.0473162 | +0.29% | 1.64x |
| 10 | TAO/USD | 54.566 | 145.6819 | +0.27% | 1.39x |
| 11 | PAXG/USD | 51.704 | 3702.43 | +0.00% | 4.32x |
| 12 | ADA/USD | 46.584 | 0.124964 | +0.11% | 3.57x |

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

- Persisted scans: 3842; predictions: 36355; observations: 2325327.
- Matured sampled outcomes across 1/6/24/48h: 104599; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 754 (sampled only; not a success-rate estimate).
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

**Writer:** 48895411240 · **Generation:** 3842 · **Legacy run:** 48895411240
**Main quote time:** 2026-12-11T23:15:26.669744+00:00 · **Legacy report time:** 2026-12-11T23:16:07.045839+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.67 | 92.54 | -0.46% | 0.74x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | XLM/USD | 0.123138 | 85.46 | +0.10% | 0.86x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.10201 | 85.15 | +0.69% | 0.11x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | XPL/USD | 0.02541 | 75.28 | -0.04% | 1.52x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 5 | SUI/USD | 0.576 | 72.25 | +0.12% | 2.16x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | BCH/USD | 189.4 | 68.79 | -0.58% | 1.89x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | PAXG/USD | 3702.43 | 66.70 | +0.00% | 4.32x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | SENT/USD | 0.025689 | 65.16 | +0.08% | 0.29x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 9 | XDG/USD | 0.0473162 | 62.96 | +0.29% | 1.64x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | ADA/USD | 0.124964 | 62.15 | +0.11% | 3.57x | STRONG 76/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 145.6819 | 59.77 | +0.27% | 1.39x | STRONG 75/100 | HIGH 55/100 | Watch |
| 12 | TON/USD | 0.782 | 57.40 | -0.13% | 0.58x | WEAK 29/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.672 | 78.11 | +1.05% | 1.11x | 8858 | MODERATE 69/100 | HIGH 68/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
