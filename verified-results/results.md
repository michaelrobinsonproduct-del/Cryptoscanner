# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T04:25:30.913910+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51723420324
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5ab66f1b4c602f2b25ce4192e6a4026d7581a8b3 (atomic ledger/results publication)
**Ledger generation:** 5342 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03743 | 77.117 | 68.772 | +3.08% | -0.27% | 1.97x | 2.7 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 61.39 | 71.229 | 56.474 | +0.33% | -0.05% | 3.68x | 1.6 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.5339 | 69.927 | 74.924 | +7.49% | -0.95% | 0.97x | 5.6 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2645 | 68.812 | 58.306 | +0.88% | +0.15% | 1.98x | 5.7 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | BAT/USD | 0.0667 | 66.285 | 66.896 | +6.50% | -0.06% | 0.97x | 20.9 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | ENA/USD | 0.1331 | 61.571 | 59.796 | +1.76% | -0.30% | 1.33x | 15.0 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ZEC/USD | 812.91 | 52.659 | 57.138 | +0.59% | -0.57% | 0.83x | 3.9 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5606 | 51.815 | 36.368 | +0.29% | +0.09% | 4.38x | 1.8 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ADA/USD | 0.131365 | 51.497 | 47.714 | +0.28% | +0.10% | 1.33x | 3.4 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XMR/USD | 387.22 | 50.274 | 58.383 | +0.80% | -0.16% | 0.27x | 4.4 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | KAS/USD | 0.02506 | 47.306 | 49.084 | +2.49% | +0.32% | 0.66x | 4.0 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | CC/USD | 0.08367 | 39.842 | 44.807 | +1.42% | +0.19% | 0.41x | 1.2 | 2026-12-25T04:25:24.259184+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 74.924 | 0.5339 | -0.95% | 0.97x |
| 2 | NIGHT/USD | 68.772 | 0.03743 | -0.27% | 1.97x |
| 3 | BAT/USD | 66.896 | 0.0667 | -0.06% | 0.97x |
| 4 | ENA/USD | 59.796 | 0.1331 | -0.30% | 1.33x |
| 5 | XMR/USD | 58.383 | 387.22 | -0.16% | 0.27x |
| 6 | NEAR/USD | 58.306 | 2.2645 | +0.15% | 1.98x |
| 7 | ZEC/USD | 57.138 | 812.91 | -0.57% | 0.83x |
| 8 | SOL/USD | 56.474 | 61.39 | -0.05% | 3.68x |
| 9 | KAS/USD | 49.084 | 0.02506 | +0.32% | 0.66x |
| 10 | ADA/USD | 47.714 | 0.131365 | +0.10% | 1.33x |
| 11 | CC/USD | 44.807 | 0.08367 | +0.19% | 0.41x |
| 12 | DOT/USD | 36.368 | 0.5606 | +0.09% | 4.38x |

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

- Persisted scans: 5342; predictions: 51809; observations: 3226036.
- Matured sampled outcomes across 1/6/24/48h: 154006; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51723420324 · **Generation:** 5342 · **Legacy run:** 51723420324
**Main quote time:** 2026-12-25T04:25:30.913910+00:00 · **Legacy report time:** 2026-12-25T04:25:59.662196+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03743 | 77.12 | -0.27% | 1.97x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 61.39 | 71.23 | -0.05% | 3.68x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ANTS/USD | 0.5339 | 69.93 | -0.95% | 0.97x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2645 | 68.81 | +0.15% | 1.98x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | BAT/USD | 0.0667 | 66.29 | -0.06% | 0.97x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 6 | ENA/USD | 0.1331 | 61.57 | -0.30% | 1.33x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 7 | ZEC/USD | 812.91 | 52.66 | -0.57% | 0.83x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 8 | DOT/USD | 0.5606 | 51.81 | +0.09% | 4.38x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | ADA/USD | 0.131365 | 51.50 | +0.10% | 1.33x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 10 | XMR/USD | 387.22 | 50.27 | -0.16% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | KAS/USD | 0.02506 | 47.31 | +0.32% | 0.66x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 12 | CC/USD | 0.08367 | 39.84 | +0.19% | 0.41x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2645 | 56.34 | +0.15% | 1.98x | 10576 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
