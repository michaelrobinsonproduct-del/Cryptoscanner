# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T21:38:04.508720+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46750372280
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8a805fbe338716c87e0166787f90f0c74f88824b (atomic ledger/results publication)
**Ledger generation:** 2640 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002953 | 84.453 | 86.166 | +5.35% | +0.24% | 0.71x | 10.2 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.244 | 82.832 | 77.528 | +3.39% | -0.17% | 1.62x | 2.5 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1073 | 80.937 | 70.391 | +3.37% | +0.09% | 2.01x | 9.3 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.096558 | 74.974 | 74.877 | +7.42% | +0.82% | 0.60x | 6.1 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.01461 | 66.732 | 68.565 | +11.70% | +1.17% | 0.23x | 27.4 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | XRP/USD | 0.95673 | 66.473 | 65.977 | +1.58% | +0.13% | 0.99x | 0.1 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 60275.3 | 66.467 | 63.660 | +1.24% | +0.12% | 1.22x | 0.0 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.07649 | 65.151 | 68.816 | +9.21% | -0.23% | 0.75x | 17.0 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | BILL/USD | 0.004604 | 65.055 | 69.472 | +11.64% | +0.44% | 0.34x | 13.0 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 846.77 | 62.521 | 56.223 | +0.44% | +0.09% | 1.58x | 3.8 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1677.99 | 58.049 | 61.076 | +0.87% | +0.19% | 0.60x | 0.1 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 73.2 | 58.004 | 61.173 | +0.98% | +0.00% | 0.68x | 1.4 | 2026-12-01T21:37:56.457299+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 86.166 | 0.002953 | +0.24% | 0.71x |
| 2 | NEAR/USD | 77.528 | 3.244 | -0.17% | 1.62x |
| 3 | CAP/USD | 74.877 | 0.096558 | +0.82% | 0.60x |
| 4 | ENA/USD | 70.391 | 0.1073 | +0.09% | 2.01x |
| 5 | BILL/USD | 69.472 | 0.004604 | +0.44% | 0.34x |
| 6 | SYRUP/USD | 68.816 | 0.07649 | -0.23% | 0.75x |
| 7 | WLFI/USD | 68.565 | 0.01461 | +1.17% | 0.23x |
| 8 | XRP/USD | 65.977 | 0.95673 | +0.13% | 0.99x |
| 9 | XBT/USD | 63.660 | 60275.3 | +0.12% | 1.22x |
| 10 | SOL/USD | 61.173 | 73.2 | +0.00% | 0.68x |
| 11 | ETH/USD | 61.076 | 1677.99 | +0.19% | 0.60x |
| 12 | ZEC/USD | 56.223 | 846.77 | +0.09% | 1.58x |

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

- Persisted scans: 2640; predictions: 23876; observations: 1600376.
- Matured sampled outcomes across 1/6/24/48h: 64025; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 252 (sampled only; not a success-rate estimate).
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

**Writer:** 46750372280 · **Generation:** 2640 · **Legacy run:** 46750372280
**Main quote time:** 2026-12-01T21:38:04.508720+00:00 · **Legacy report time:** 2026-12-01T21:39:06.521732+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002953 | 84.45 | +0.24% | 0.71x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 2 | NEAR/USD | 3.244 | 82.83 | -0.17% | 1.62x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1073 | 80.94 | +0.09% | 2.01x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.096558 | 74.97 | +0.82% | 0.60x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 5 | WLFI/USD | 0.01461 | 66.73 | +1.17% | 0.23x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 6 | XRP/USD | 0.95673 | 66.47 | +0.13% | 0.99x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 60275.3 | 66.47 | +0.12% | 1.22x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | SYRUP/USD | 0.07649 | 65.15 | -0.23% | 0.75x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | BILL/USD | 0.004604 | 65.05 | +0.44% | 0.34x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 10 | ZEC/USD | 846.77 | 62.52 | +0.09% | 1.58x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1677.99 | 58.05 | +0.19% | 0.60x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 73.2 | 58.00 | +0.00% | 0.68x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1071 | 77.31 | +0.09% | 2.01x | 5355 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
