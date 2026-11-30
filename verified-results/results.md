# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T08:59:00.098250+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46385717698
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 79af6379c646ba0ddc9bce5dc38d141a3b48e2ee (atomic ledger/results publication)
**Ledger generation:** 2423 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 4.077 | 91.324 | 64.746 | +6.75% | +3.86% | 1.73x | 35.9 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9904 | 66.237 | 61.260 | +1.23% | +0.13% | 1.43x | 4.7 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DOT/USD | 0.6416 | 59.615 | 43.912 | +1.73% | +0.14% | 3.32x | 1.6 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.07725 | 57.723 | 64.705 | +6.91% | -0.58% | 0.59x | 29.8 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | BCH/USD | 210.9 | 56.157 | 39.753 | +0.33% | +0.28% | 2.56x | 4.3 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 71.58 | 54.683 | 56.853 | +0.36% | +0.07% | 0.75x | 1.4 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0576021 | 53.892 | 54.125 | +0.29% | -0.35% | 1.15x | 0.2 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 66.43 | 53.646 | 60.092 | +0.83% | -0.05% | 0.38x | 1.5 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | BAT/USD | 0.07446 | 48.294 | 38.610 | +1.26% | -1.06% | 9.72x | 2.7 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 10 | XLM/USD | 0.122622 | 45.848 | 48.761 | +0.50% | -0.02% | 0.72x | 2.3 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.515e-06 | 43.957 | 50.772 | +1.27% | -0.26% | 0.45x | 2.8 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 92.52 | 39.189 | 41.984 | +0.99% | +0.17% | 0.63x | 3.2 | 2026-11-30T08:58:53.222420+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 64.746 | 4.077 | +3.86% | 1.73x |
| 2 | USELESS/USD | 64.705 | 0.07725 | -0.58% | 0.59x |
| 3 | NEAR/USD | 61.260 | 2.9904 | +0.13% | 1.43x |
| 4 | HYPE/USD | 60.092 | 66.43 | -0.05% | 0.38x |
| 5 | SOL/USD | 56.853 | 71.58 | +0.07% | 0.75x |
| 6 | XDG/USD | 54.125 | 0.0576021 | -0.35% | 1.15x |
| 7 | PEPE/USD | 50.772 | 3.515e-06 | -0.26% | 0.45x |
| 8 | XLM/USD | 48.761 | 0.122622 | -0.02% | 0.72x |
| 9 | DOT/USD | 43.912 | 0.6416 | +0.14% | 3.32x |
| 10 | AAVE/USD | 41.984 | 92.52 | +0.17% | 0.63x |
| 11 | BCH/USD | 39.753 | 210.9 | +0.28% | 2.56x |
| 12 | BAT/USD | 38.610 | 0.07446 | -1.06% | 9.72x |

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

- Persisted scans: 2423; predictions: 21423; observations: 1468019.
- Matured sampled outcomes across 1/6/24/48h: 55255; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46385717698 · **Generation:** 2423 · **Legacy run:** 46385717698
**Main quote time:** 2026-11-30T08:59:00.098250+00:00 · **Legacy report time:** 2026-11-30T08:59:43.277928+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.077 | 91.32 | +3.86% | 1.73x | STRONG 86/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9904 | 66.24 | +0.13% | 1.43x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | DOT/USD ⭐ | 0.6416 | 59.62 | +0.14% | 3.32x | STRONG 85/100 | HIGH 60/100 | Watch |
| 4 | USELESS/USD | 0.07725 | 57.72 | -0.58% | 0.59x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 5 | BCH/USD | 210.9 | 56.16 | +0.28% | 2.56x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 71.58 | 54.68 | +0.07% | 0.75x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0576021 | 53.89 | -0.35% | 1.15x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 66.43 | 53.65 | -0.05% | 0.38x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | BAT/USD | 0.07446 | 48.29 | -1.06% | 9.72x | MODERATE 54/100 | VERY_HIGH 77/100 | Watch |
| 10 | XLM/USD | 0.122622 | 45.85 | -0.02% | 0.72x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEPE/USD | 3.515e-06 | 43.96 | -0.26% | 0.45x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AAVE/USD | 92.52 | 39.19 | +0.17% | 0.63x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.0914 | 80.19 | +3.86% | 1.73x | 1997 | STRONG 80/100 | VERY_HIGH 77/100 | Watch |
| 2 | DOT/USD ⭐ | 0.6415 | 64.41 | +0.14% | 3.32x | 8073 | STRONG 87/100 | HIGH 60/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.9886 | 59.44 | +0.13% | 1.43x | 13183 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, NEAR/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
