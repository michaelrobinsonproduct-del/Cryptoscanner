# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T21:06:01.404831+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53037404195
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7fb437d233a73570154aca07ea80ecc7bfd045b6 (atomic ledger/results publication)
**Ledger generation:** 6086 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 71.11 | 102.657 | 98.593 | +7.47% | +0.40% | 1.21x | 2.8 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 1031.61 | 98.226 | 95.034 | +5.98% | +0.71% | 0.96x | 3.7 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003627 | 75.458 | 77.961 | +4.16% | +0.53% | 0.49x | 5.5 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.1007 | 72.050 | 76.752 | +3.46% | +0.54% | 0.26x | 5.0 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZAMA/USD | 0.0383 | 72.028 | 74.962 | +5.89% | -0.18% | 0.80x | 2.6 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | STRK/USD | 0.07552 | 69.733 | 64.085 | +2.62% | -0.05% | 1.59x | 18.5 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 7 | PAXG/USD | 3549.32 | 63.880 | 49.068 | +1.21% | -0.04% | 4.55x | 0.5 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.9511 | 48.866 | 52.670 | +3.85% | -0.67% | 0.95x | 13.7 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.72688 | 45.334 | 44.954 | +1.42% | -0.03% | 1.05x | 19.4 | 2026-12-31T21:05:54.860340+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.593 | 71.11 | +0.40% | 1.21x |
| 2 | ZEC/USD | 95.034 | 1031.61 | +0.71% | 0.96x |
| 3 | PUMP/USD | 77.961 | 0.003627 | +0.53% | 0.49x |
| 4 | CC/USD | 76.752 | 0.1007 | +0.54% | 0.26x |
| 5 | ZAMA/USD | 74.962 | 0.0383 | -0.18% | 0.80x |
| 6 | STRK/USD | 64.085 | 0.07552 | -0.05% | 1.59x |
| 7 | ATOM/USD | 52.670 | 0.9511 | -0.67% | 0.95x |
| 8 | PAXG/USD | 49.068 | 3549.32 | -0.04% | 4.55x |
| 9 | DGAI/USD | 44.954 | 0.72688 | -0.03% | 1.05x |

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

- Persisted scans: 6086; predictions: 59003; observations: 3675576.
- Matured sampled outcomes across 1/6/24/48h: 182266; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1312 (sampled only; not a success-rate estimate).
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

**Writer:** 53037404195 · **Generation:** 6086 · **Legacy run:** 53037404195
**Main quote time:** 2026-12-31T21:06:01.404831+00:00 · **Legacy report time:** 2026-12-31T21:06:35.143796+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 71.11 | 102.66 | +0.40% | 1.21x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 1031.61 | 98.23 | +0.71% | 0.96x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD | 0.003627 | 75.46 | +0.53% | 0.49x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.1007 | 72.05 | +0.54% | 0.26x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZAMA/USD | 0.0383 | 72.03 | -0.18% | 0.80x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 6 | STRK/USD | 0.07552 | 69.73 | -0.05% | 1.59x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 7 | PAXG/USD | 3549.32 | 63.88 | -0.04% | 4.55x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | ATOM/USD | 0.9511 | 48.87 | -0.67% | 0.95x | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | DGAI/USD | 0.72688 | 45.33 | -0.03% | 1.05x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 71.06 | 99.21 | +0.40% | 1.21x | 18476 | STRONG 95/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
