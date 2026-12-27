# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T20:06:26.224343+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52163451298
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 04bfc25eb90c8e21782e022c4b883780ebceeca2 (atomic ledger/results publication)
**Ledger generation:** 5602 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 403.43 | 85.409 | 76.792 | +3.68% | +0.71% | 1.51x | 7.9 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003372 | 75.449 | 77.657 | +7.77% | +0.00% | 0.78x | 8.9 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04032 | 72.614 | 76.067 | +5.16% | -0.81% | 1.06x | 7.4 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SPX/USD | 0.2777 | 71.282 | 59.147 | +5.83% | -0.57% | 3.23x | 25.2 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 821.05 | 69.346 | 66.146 | +2.17% | -0.88% | 1.76x | 8.0 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 50049 | 69.048 | 65.652 | +1.52% | -0.27% | 1.48x | 0.0 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71823 | 68.478 | 68.791 | +4.23% | +0.03% | 0.95x | 8.1 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.9 | 67.737 | 65.628 | +1.64% | -0.33% | 1.37x | 1.6 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1604.11 | 59.035 | 66.497 | +1.65% | -0.24% | 0.38x | 0.1 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SHIB/USD | 3.203e-06 | 51.462 | 37.553 | +1.07% | -0.22% | 6.46x | 3.1 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | TAO/USD | 186.6283 | 49.795 | 55.444 | +0.50% | -0.14% | 0.50x | 6.1 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LTC/USD | 42.41 | 48.045 | 49.825 | +0.55% | -0.49% | 1.07x | 4.7 | 2026-12-27T20:06:19.898807+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 77.657 | 0.003372 | +0.00% | 0.78x |
| 2 | XMR/USD | 76.792 | 403.43 | +0.71% | 1.51x |
| 3 | NIGHT/USD | 76.067 | 0.04032 | -0.81% | 1.06x |
| 4 | DGAI/USD | 68.791 | 0.71823 | +0.03% | 0.95x |
| 5 | ETH/USD | 66.497 | 1604.11 | -0.24% | 0.38x |
| 6 | ZEC/USD | 66.146 | 821.05 | -0.88% | 1.76x |
| 7 | XBT/USD | 65.652 | 50049 | -0.27% | 1.48x |
| 8 | SOL/USD | 65.628 | 60.9 | -0.33% | 1.37x |
| 9 | SPX/USD | 59.147 | 0.2777 | -0.57% | 3.23x |
| 10 | TAO/USD | 55.444 | 186.6283 | -0.14% | 0.50x |
| 11 | LTC/USD | 49.825 | 42.41 | -0.49% | 1.07x |
| 12 | SHIB/USD | 37.553 | 3.203e-06 | -0.22% | 6.46x |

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

- Persisted scans: 5602; predictions: 54096; observations: 3382903.
- Matured sampled outcomes across 1/6/24/48h: 164128; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52163451298 · **Generation:** 5602 · **Legacy run:** 52163451298
**Main quote time:** 2026-12-27T20:06:26.224343+00:00 · **Legacy report time:** 2026-12-27T20:06:53.626510+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 403.43 | 85.41 | +0.71% | 1.51x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.003372 | 75.45 | +0.00% | 0.78x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD | 0.04032 | 72.61 | -0.81% | 1.06x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 4 | SPX/USD | 0.2777 | 71.28 | -0.57% | 3.23x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 5 | ZEC/USD | 821.05 | 69.35 | -0.88% | 1.76x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 50049 | 69.05 | -0.27% | 1.48x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | DGAI/USD | 0.71823 | 68.48 | +0.03% | 0.95x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.9 | 67.74 | -0.33% | 1.37x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1604.11 | 59.03 | -0.24% | 0.38x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | SHIB/USD | 3.203e-06 | 51.46 | -0.22% | 6.46x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 11 | TAO/USD | 186.6283 | 49.79 | -0.14% | 0.50x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LTC/USD | 42.41 | 48.05 | -0.49% | 1.07x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 403 | 84.00 | +0.71% | 1.51x | 9605 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
