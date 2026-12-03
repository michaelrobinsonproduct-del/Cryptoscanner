# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T07:53:59.457434+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47061133355
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 7534b2dd33989bbd9f386ac09f75ae5316078855 (atomic ledger/results publication)
**Ledger generation:** 2832 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.02713 | 94.945 | 73.399 | +8.87% | +4.12% | 1.09x | 11.1 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.08735 | 78.029 | 78.621 | +9.98% | +0.60% | 0.64x | 16.0 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.09785 | 45.187 | 35.637 | +1.01% | +0.84% | 1.53x | 20.5 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CT/USD | 0.1393 | 44.549 | 48.864 | +3.57% | +0.00% | 0.57x | 14.3 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7782 | 41.020 | 37.943 | +0.34% | +0.47% | 1.07x | 6.4 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PAXG/USD | 3644.75 | 33.328 | 41.865 | +0.42% | -0.11% | 0.20x | 1.5 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3645.5 | 30.060 | 34.555 | +0.37% | -0.11% | 0.61x | 0.8 | 2026-12-03T07:53:56.582632+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 78.621 | 0.08735 | +0.60% | 0.64x |
| 2 | STRK/USD | 73.399 | 0.02713 | +4.12% | 1.09x |
| 3 | CT/USD | 48.864 | 0.1393 | +0.00% | 0.57x |
| 4 | PAXG/USD | 41.865 | 3644.75 | -0.11% | 0.20x |
| 5 | TRUMP/USD | 37.943 | 0.7782 | +0.47% | 1.07x |
| 6 | USELESS/USD | 35.637 | 0.09785 | +0.84% | 1.53x |
| 7 | XAUT/USD | 34.555 | 3645.5 | -0.11% | 0.61x |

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

- Persisted scans: 2832; predictions: 25965; observations: 1717609.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26230. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47061133355 · **Generation:** 2832 · **Legacy run:** 47061133355
**Main quote time:** 2026-12-03T07:53:59.457434+00:00 · **Legacy report time:** 2026-12-03T07:54:58.075077+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.02713 | 94.95 | +4.12% | 1.09x | STRONG 87/100 | VERY_HIGH 83/100 | Watch |
| 2 | ALGO/USD | 0.08735 | 78.03 | +0.60% | 0.64x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.09785 | 45.19 | +0.84% | 1.53x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 4 | CT/USD | 0.1393 | 44.55 | +0.00% | 0.57x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 5 | TRUMP/USD ⭐ | 0.7782 | 41.02 | +0.47% | 1.07x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 6 | PAXG/USD | 3644.75 | 33.33 | -0.11% | 0.20x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XAUT/USD | 3645.5 | 30.06 | -0.11% | 0.61x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 0.9834 | 81.93 | +2.89% | 1.11x | 3104 | MODERATE 61/100 | EXTREME 89/100 | Do nothing |
| 2 | STRK/USD ⭐ | 0.0272 | 80.75 | +4.12% | 1.09x | 3396 | STRONG 80/100 | VERY_HIGH 83/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.09744 | 38.98 | +0.84% | 1.53x | 5247 | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.7776 | 36.78 | +0.47% | 1.07x | 6787 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, USELESS/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
