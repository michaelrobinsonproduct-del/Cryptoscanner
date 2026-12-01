# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T21:48:34.869219+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46752215459
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** dca22c72458609f770813d1d15f4dfc6202e2c79 (atomic ledger/results publication)
**Ledger generation:** 2641 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1411 | 93.831 | 80.682 | +6.17% | +2.01% | 1.31x | 14.1 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002945 | 74.139 | 84.110 | +5.07% | -0.27% | 0.14x | 10.2 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.07656 | 73.126 | 70.123 | +9.31% | -0.16% | 1.38x | 14.4 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | CAP/USD | 0.096289 | 71.261 | 75.106 | +7.12% | -0.56% | 0.90x | 5.6 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.2385 | 71.087 | 75.990 | +3.22% | -0.51% | 0.76x | 3.1 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.17 | 65.761 | 56.326 | +0.29% | +0.01% | 1.94x | 1.5 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.7418 | 65.598 | 67.799 | +4.84% | +0.36% | 0.60x | 1.7 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | ZEC/USD | 846.93 | 61.783 | 56.417 | +0.46% | -0.29% | 1.68x | 3.7 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 60341.4 | 60.775 | 64.437 | +1.35% | -0.05% | 0.66x | 0.0 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 73.2 | 58.896 | 61.173 | +0.98% | -0.12% | 0.83x | 1.4 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.107 | 58.879 | 68.293 | +3.08% | -0.65% | 0.38x | 9.4 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.95724 | 56.538 | 66.356 | +1.63% | -0.12% | 0.08x | 0.1 | 2026-12-01T21:48:26.667363+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 84.110 | 0.002945 | -0.27% | 0.14x |
| 2 | XTEN/USD | 80.682 | 0.1411 | +2.01% | 1.31x |
| 3 | NEAR/USD | 75.990 | 3.2385 | -0.51% | 0.76x |
| 4 | CAP/USD | 75.106 | 0.096289 | -0.56% | 0.90x |
| 5 | SYRUP/USD | 70.123 | 0.07656 | -0.16% | 1.38x |
| 6 | ENA/USD | 68.293 | 0.107 | -0.65% | 0.38x |
| 7 | PEARL/USD | 67.799 | 1.7418 | +0.36% | 0.60x |
| 8 | XRP/USD | 66.356 | 0.95724 | -0.12% | 0.08x |
| 9 | XBT/USD | 64.437 | 60341.4 | -0.05% | 0.66x |
| 10 | SOL/USD | 61.173 | 73.2 | -0.12% | 0.83x |
| 11 | ZEC/USD | 56.417 | 846.93 | -0.29% | 1.68x |
| 12 | HYPE/USD | 56.326 | 68.17 | +0.01% | 1.94x |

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

- Persisted scans: 2641; predictions: 23888; observations: 1600987.
- Matured sampled outcomes across 1/6/24/48h: 64071; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 253 (sampled only; not a success-rate estimate).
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

**Writer:** 46752215459 · **Generation:** 2641 · **Legacy run:** 46752215459
**Main quote time:** 2026-12-01T21:48:34.869219+00:00 · **Legacy report time:** 2026-12-01T21:49:27.852494+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1411 | 93.83 | +2.01% | 1.31x | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.002945 | 74.14 | -0.27% | 0.14x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 3 | SYRUP/USD | 0.07656 | 73.13 | -0.16% | 1.38x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 4 | CAP/USD | 0.096289 | 71.26 | -0.56% | 0.90x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 5 | NEAR/USD | 3.2385 | 71.09 | -0.51% | 0.76x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 68.17 | 65.76 | +0.01% | 1.94x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 7 | PEARL/USD | 1.7418 | 65.60 | +0.36% | 0.60x | MODERATE 63/100 | VERY_HIGH 75/100 | Watch |
| 8 | ZEC/USD | 846.93 | 61.78 | -0.29% | 1.68x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 60341.4 | 60.77 | -0.05% | 0.66x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 73.2 | 58.90 | -0.12% | 0.83x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | ENA/USD | 0.107 | 58.88 | -0.65% | 0.38x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XRP/USD | 0.95724 | 56.54 | -0.12% | 0.08x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1411 | 85.99 | +2.01% | 1.31x | 11257 | STRONG 83/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** XTEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
