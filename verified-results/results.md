# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T14:28:49.935414+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47126326388
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 881619d210e9162a6dabc8d3e25917a12642417e (atomic ledger/results publication)
**Ledger generation:** 2871 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.4433 | 97.912 | 89.819 | +9.61% | +1.14% | 1.24x | 20.4 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ZEC/USD | 829.59 | 89.346 | 92.467 | +7.75% | -1.12% | 1.25x | 15.1 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | CT/USD | 0.1445 | 81.957 | 69.715 | +7.43% | -0.55% | 2.88x | 13.8 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | INJ/USD | 6.337 | 81.101 | 75.587 | +5.20% | +0.28% | 1.41x | 12.6 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8368 | 73.291 | 64.695 | +7.89% | +0.56% | 1.58x | 40.6 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | PAXG/USD | 3728.79 | 72.058 | 73.641 | +2.74% | +0.03% | 0.83x | 1.1 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | FET/USD | 0.1216 | 68.946 | 48.516 | +2.10% | +1.09% | 10.08x | 8.2 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | BAT/USD | 0.07491 | 66.523 | 62.485 | +5.76% | +0.00% | 1.40x | 20.0 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.56983 | 65.507 | 41.021 | +1.68% | +2.58% | 2.16x | 9.0 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XPL/USD | 0.04691 | 64.903 | 52.675 | +3.21% | -0.55% | 5.66x | 6.4 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XAUT/USD | 3724.4 | 63.849 | 56.642 | +2.54% | -0.04% | 1.74x | 0.3 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | OP/USD | 0.07357 | 49.763 | 47.353 | +2.65% | +0.16% | 1.16x | 8.2 | 2026-12-03T14:28:41.667584+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 92.467 | 829.59 | -1.12% | 1.25x |
| 2 | NEAR/USD | 89.819 | 3.4433 | +1.14% | 1.24x |
| 3 | INJ/USD | 75.587 | 6.337 | +0.28% | 1.41x |
| 4 | PAXG/USD | 73.641 | 3728.79 | +0.03% | 0.83x |
| 5 | CT/USD | 69.715 | 0.1445 | -0.55% | 2.88x |
| 6 | TRUMP/USD | 64.695 | 0.8368 | +0.56% | 1.58x |
| 7 | BAT/USD | 62.485 | 0.07491 | +0.00% | 1.40x |
| 8 | XAUT/USD | 56.642 | 3724.4 | -0.04% | 1.74x |
| 9 | XPL/USD | 52.675 | 0.04691 | -0.55% | 5.66x |
| 10 | FET/USD | 48.516 | 0.1216 | +1.09% | 10.08x |
| 11 | OP/USD | 47.353 | 0.07357 | +0.16% | 1.16x |
| 12 | MORPHO/USD | 41.021 | 1.56983 | +2.58% | 2.16x |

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

- Persisted scans: 2871; predictions: 26155; observations: 1741397.
- Matured sampled outcomes across 1/6/24/48h: 72788; gap abstentions: 27411. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 397 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47126326388 · **Generation:** 2871 · **Legacy run:** 47126326388
**Main quote time:** 2026-12-03T14:28:49.935414+00:00 · **Legacy report time:** 2026-12-03T14:29:44.762219+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.4433 | 97.91 | +1.14% | 1.24x | STRONG 84/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD | 829.59 | 89.35 | -1.12% | 1.25x | MODERATE 50/100 | VERY_HIGH 78/100 | Watch |
| 3 | CT/USD | 0.1445 | 81.96 | -0.55% | 2.88x | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 4 | INJ/USD ⭐ | 6.337 | 81.10 | +0.28% | 1.41x | STRONG 91/100 | HIGH 61/100 | Watch |
| 5 | TRUMP/USD ⭐ | 0.8368 | 73.29 | +0.56% | 1.58x | STRONG 77/100 | VERY_HIGH 77/100 | Watch |
| 6 | PAXG/USD | 3728.79 | 72.06 | +0.03% | 0.83x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 7 | FET/USD ⭐ | 0.1216 | 68.95 | +1.09% | 10.08x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | BAT/USD | 0.07491 | 66.52 | +0.00% | 1.40x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 9 | MORPHO/USD ⭐ | 1.56983 | 65.51 | +2.58% | 2.16x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 10 | XPL/USD | 0.04691 | 64.90 | -0.55% | 5.66x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 11 | XAUT/USD | 3724.4 | 63.85 | -0.04% | 1.74x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | OP/USD ⭐ | 0.07357 | 49.76 | +0.16% | 1.16x | MODERATE 60/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.435 | 89.38 | +1.14% | 1.24x | 45213 | STRONG 85/100 | HIGH 68/100 | Watch |
| 2 | INJ/USD ⭐ | 6.317 | 81.78 | +0.28% | 1.41x | 10380 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.84 | 80.03 | +0.56% | 1.58x | 7065 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | FET/USD ⭐ | 0.1216 | 63.21 | +1.09% | 10.08x | 3852 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 5 | MORPHO/USD ⭐ | 1.57506 | 60.87 | +2.58% | 2.16x | 3640 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 6 | OP/USD ⭐ | 0.07362 | 57.51 | +0.16% | 1.16x | 2695 | MODERATE 64/100 | HIGH 67/100 | Watch |
| 7 | SPK/USD | 0.013716 | 54.64 | +0.62% | 2.06x | 2291 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NEAR/USD, INJ/USD, TRUMP/USD, FET/USD, MORPHO/USD, OP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
