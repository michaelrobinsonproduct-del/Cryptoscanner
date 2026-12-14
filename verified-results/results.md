# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T21:07:58.686255+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49392424973
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 790255405557f4f656cba8ba6b4b7432067802a8 (atomic ledger/results publication)
**Ledger generation:** 4159 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00729 | 87.327 | 71.642 | +7.84% | +0.14% | 3.05x | 27.4 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04065 | 84.632 | 75.357 | +5.83% | +1.15% | 1.35x | 14.8 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SYN/USD | 0.0694 | 69.661 | 56.822 | +5.79% | -0.43% | 7.33x | 28.8 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | SAPIEN/USD | 0.03832 | 58.036 | 69.294 | +6.53% | -0.99% | 0.37x | 15.7 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.277646 | 54.695 | 40.181 | +0.52% | -0.10% | 2.72x | 2.1 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.64 | 49.159 | 55.542 | +0.31% | -0.18% | 0.45x | 3.2 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.0706 | 39.567 | 37.181 | +0.67% | -0.61% | 1.54x | 5.7 | 2026-12-14T21:07:51.831683+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 75.357 | 0.04065 | +1.15% | 1.35x |
| 2 | MON/USD | 71.642 | 0.00729 | +0.14% | 3.05x |
| 3 | SAPIEN/USD | 69.294 | 0.03832 | -0.99% | 0.37x |
| 4 | SYN/USD | 56.822 | 0.0694 | -0.43% | 7.33x |
| 5 | HYPE/USD | 55.542 | 61.64 | -0.18% | 0.45x |
| 6 | TRX/USD | 40.181 | 0.277646 | -0.10% | 2.72x |
| 7 | CC/USD | 37.181 | 0.0706 | -0.61% | 1.54x |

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

- Persisted scans: 4159; predictions: 40024; observations: 2516064.
- Matured sampled outcomes across 1/6/24/48h: 119097; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49392424973 · **Generation:** 4159 · **Legacy run:** 49392424973
**Main quote time:** 2026-12-14T21:07:58.686255+00:00 · **Legacy report time:** 2026-12-14T21:08:23.931738+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00729 | 87.33 | +0.14% | 3.05x | STRONG 89/100 | HIGH 67/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04065 | 84.63 | +1.15% | 1.35x | STRONG 92/100 | HIGH 61/100 | Watch |
| 3 | SYN/USD | 0.0694 | 69.66 | -0.43% | 7.33x | MODERATE 55/100 | EXTREME 85/100 | Do nothing |
| 4 | SAPIEN/USD | 0.03832 | 58.04 | -0.99% | 0.37x | WEAK 29/100 | EXTREME 87/100 | Do nothing |
| 5 | TRX/USD | 0.277646 | 54.70 | -0.10% | 2.72x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 61.64 | 49.16 | -0.18% | 0.45x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CC/USD | 0.0706 | 39.57 | -0.61% | 1.54x | WEAK 40/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0073 | 84.62 | +0.14% | 3.05x | 6222 | STRONG 92/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04065 | 82.02 | +1.15% | 1.35x | 6038 | STRONG 91/100 | HIGH 61/100 | Watch |

**Same-run overlap:** MON/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
