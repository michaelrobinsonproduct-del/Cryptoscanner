# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T12:30:25.940113+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48059543767
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 479b219658fc952fa5f783551d42d69cb64fb688 (atomic ledger/results publication)
**Ledger generation:** 3430 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 581; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 342.71 | 97.896 | 98.540 | +8.51% | +0.54% | 0.67x | 2.9 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | AAVE/USD | 93.2 | 91.369 | 81.303 | +9.80% | -0.18% | 2.10x | 6.4 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 760.67 | 87.559 | 72.481 | +2.84% | +0.02% | 23.26x | 4.9 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SENT/USD | 0.023833 | 84.952 | 72.766 | +6.93% | -0.56% | 5.05x | 5.9 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SOL/USD | 60.31 | 80.383 | 68.502 | +2.05% | +0.20% | 2.09x | 1.7 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002483 | 78.913 | 77.634 | +6.75% | +0.61% | 0.82x | 8.0 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.71e-06 | 77.726 | 71.022 | +3.34% | +0.00% | 1.67x | 5.4 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.80397 | 76.526 | 70.214 | +2.18% | +0.56% | 1.35x | 0.1 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 35.96 | 73.847 | 70.801 | +2.65% | +0.03% | 1.29x | 5.6 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 59.69 | 72.656 | 77.302 | +3.31% | -0.27% | 0.67x | 1.7 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0493018 | 67.966 | 64.657 | +1.57% | +0.51% | 1.07x | 2.7 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ETH/USD | 1454.72 | 67.926 | 61.131 | +0.88% | -0.02% | 1.69x | 0.1 | 2026-12-08T12:30:17.576868+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 98.540 | 342.71 | +0.54% | 0.67x |
| 2 | AAVE/USD | 81.303 | 93.2 | -0.18% | 2.10x |
| 3 | PUMP/USD | 77.634 | 0.002483 | +0.61% | 0.82x |
| 4 | HYPE/USD | 77.302 | 59.69 | -0.27% | 0.67x |
| 5 | SENT/USD | 72.766 | 0.023833 | -0.56% | 5.05x |
| 6 | ZEC/USD | 72.481 | 760.67 | +0.02% | 23.26x |
| 7 | PEPE/USD | 71.022 | 3.71e-06 | +0.00% | 1.67x |
| 8 | LTC/USD | 70.801 | 35.96 | +0.03% | 1.29x |
| 9 | XRP/USD | 70.214 | 0.80397 | +0.56% | 1.35x |
| 10 | SOL/USD | 68.502 | 60.31 | +0.20% | 2.09x |
| 11 | XDG/USD | 64.657 | 0.0493018 | +0.51% | 1.07x |
| 12 | ETH/USD | 61.131 | 1454.72 | -0.02% | 1.69x |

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

- Persisted scans: 3430; predictions: 32080; observations: 2080207.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 33702. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48059543767 · **Generation:** 3430 · **Legacy run:** 48059543767
**Main quote time:** 2026-12-08T12:30:25.940113+00:00 · **Legacy report time:** 2026-12-08T12:31:06.830908+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 342.71 | 97.90 | +0.54% | 0.67x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | AAVE/USD | 93.2 | 91.37 | -0.18% | 2.10x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 760.67 | 87.56 | +0.02% | 23.26x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | SENT/USD | 0.023833 | 84.95 | -0.56% | 5.05x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 5 | SOL/USD ⭐ | 60.31 | 80.38 | +0.20% | 2.09x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD | 0.002483 | 78.91 | +0.61% | 0.82x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 7 | PEPE/USD | 3.71e-06 | 77.73 | +0.00% | 1.67x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD ⭐ | 0.80397 | 76.53 | +0.56% | 1.35x | STRONG 93/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 35.96 | 73.85 | +0.03% | 1.29x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD | 59.69 | 72.66 | -0.27% | 0.67x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0493018 | 67.97 | +0.51% | 1.07x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | ETH/USD | 1454.72 | 67.93 | -0.02% | 1.69x | MODERATE 54/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.80436 | 79.88 | +0.56% | 1.35x | 33766 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 60.37 | 79.42 | +0.20% | 2.09x | 42258 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
