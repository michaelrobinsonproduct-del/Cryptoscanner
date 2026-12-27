# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T08:36:46.417553+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52081607511
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2b9a029926410d0695f8d8f723dca7ccb0d3504d (atomic ledger/results publication)
**Ledger generation:** 5555 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.7006 | 81.913 | 59.315 | +3.45% | +1.52% | 19.19x | 9.6 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1595.65 | 76.033 | 62.744 | +1.11% | +0.11% | 2.28x | 0.1 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 811.13 | 69.740 | 60.106 | +0.93% | +0.21% | 1.86x | 2.8 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0641 | 68.175 | 68.005 | +5.06% | -0.45% | 1.24x | 12.5 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SOL/USD | 60.45 | 67.002 | 60.364 | +0.88% | +0.22% | 1.56x | 1.7 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 49690.2 | 60.984 | 60.557 | +0.80% | -0.04% | 1.07x | 0.0 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10741 | 59.634 | 48.045 | +1.18% | +0.36% | 1.98x | 1.9 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.80744 | 54.700 | 57.261 | +0.42% | +0.13% | 0.68x | 1.4 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5778 | 50.727 | 52.324 | +1.33% | +0.54% | 0.57x | 1.7 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.039 | 49.206 | 50.439 | +1.72% | +0.18% | 0.79x | 2.6 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.69408 | 44.168 | 45.399 | +0.72% | -0.04% | 0.90x | 5.6 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.116316 | 40.463 | 45.076 | +0.71% | +0.26% | 0.41x | 1.2 | 2026-12-27T08:36:38.693423+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 68.005 | 0.0641 | -0.45% | 1.24x |
| 2 | ETH/USD | 62.744 | 1595.65 | +0.11% | 2.28x |
| 3 | XBT/USD | 60.557 | 49690.2 | -0.04% | 1.07x |
| 4 | SOL/USD | 60.364 | 60.45 | +0.22% | 1.56x |
| 5 | ZEC/USD | 60.106 | 811.13 | +0.21% | 1.86x |
| 6 | UNI/USD | 59.315 | 4.7006 | +1.52% | 19.19x |
| 7 | XRP/USD | 57.261 | 0.80744 | +0.13% | 0.68x |
| 8 | SUI/USD | 52.324 | 0.5778 | +0.54% | 0.57x |
| 9 | NIGHT/USD | 50.439 | 0.039 | +0.18% | 0.79x |
| 10 | ALGO/USD | 48.045 | 0.10741 | +0.36% | 1.98x |
| 11 | DGAI/USD | 45.399 | 0.69408 | -0.04% | 0.90x |
| 12 | XLM/USD | 45.076 | 0.116316 | +0.26% | 0.41x |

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

- Persisted scans: 5555; predictions: 53536; observations: 3354515.
- Matured sampled outcomes across 1/6/24/48h: 162309; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52081607511 · **Generation:** 5555 · **Legacy run:** 52081607511
**Main quote time:** 2026-12-27T08:36:46.417553+00:00 · **Legacy report time:** 2026-12-27T08:37:19.627970+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7006 | 81.91 | +1.52% | 19.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1595.65 | 76.03 | +0.11% | 2.28x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 811.13 | 69.74 | +0.21% | 1.86x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.0641 | 68.17 | -0.45% | 1.24x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 5 | SOL/USD ⭐ | 60.45 | 67.00 | +0.22% | 1.56x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD | 49690.2 | 60.98 | -0.04% | 1.07x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | ALGO/USD ⭐ | 0.10741 | 59.63 | +0.36% | 1.98x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD | 0.80744 | 54.70 | +0.13% | 0.68x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5778 | 50.73 | +0.54% | 0.57x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | NIGHT/USD | 0.039 | 49.21 | +0.18% | 0.79x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 11 | DGAI/USD | 0.69408 | 44.17 | -0.04% | 0.90x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 12 | XLM/USD | 0.116316 | 40.46 | +0.26% | 0.41x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7006 | 82.86 | +1.52% | 19.19x | 3954 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1595.31 | 67.11 | +0.11% | 2.28x | 28614 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 60.41 | 61.37 | +0.22% | 1.56x | 22558 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 810.73 | 57.27 | +0.21% | 1.86x | 14451 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 5 | ALGO/USD ⭐ | 0.10741 | 56.98 | +0.36% | 1.98x | 4588 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** UNI/USD, ETH/USD, ZEC/USD, SOL/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
