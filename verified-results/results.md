# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T07:25:31.096386+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49741923631
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 20514c96fd29c99b4163a05a832ec197b7a24a42 (atomic ledger/results publication)
**Ledger generation:** 4352 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.038 | 95.078 | 83.222 | +4.59% | +0.38% | 2.00x | 7.8 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8167 | 79.218 | 65.652 | +7.74% | +1.10% | 1.81x | 25.7 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LTC/USD | 41.95 | 79.188 | 75.712 | +3.30% | +0.24% | 1.23x | 4.8 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 55.26 | 78.449 | 59.713 | +0.80% | +0.75% | 5.48x | 1.8 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 23.93 | 75.876 | 70.810 | +3.96% | +0.58% | 1.22x | 11.3 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 620.09 | 72.223 | 56.569 | +0.50% | +0.13% | 6.25x | 3.9 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1392.53 | 70.078 | 61.750 | +0.97% | +0.84% | 1.42x | 0.1 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 63.19 | 68.267 | 67.299 | +1.87% | +0.94% | 0.63x | 1.6 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.501e-06 | 66.061 | 48.477 | +1.27% | +0.52% | 2.57x | 5.7 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CFX/USD | 0.03226 | 64.534 | 59.935 | +8.36% | +1.29% | 0.82x | 34.1 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5446 | 56.983 | 47.880 | +2.06% | +0.41% | 1.71x | 3.7 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 12 | INJ/USD | 4.746 | 50.493 | 43.954 | +1.50% | +0.38% | 1.46x | 4.2 | 2026-12-16T07:25:22.891734+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 83.222 | 151.038 | +0.38% | 2.00x |
| 2 | LTC/USD | 75.712 | 41.95 | +0.24% | 1.23x |
| 3 | VVV/USD | 70.810 | 23.93 | +0.58% | 1.22x |
| 4 | HYPE/USD | 67.299 | 63.19 | +0.94% | 0.63x |
| 5 | TRUMP/USD | 65.652 | 0.8167 | +1.10% | 1.81x |
| 6 | ETH/USD | 61.750 | 1392.53 | +0.84% | 1.42x |
| 7 | CFX/USD | 59.935 | 0.03226 | +1.29% | 0.82x |
| 8 | SOL/USD | 59.713 | 55.26 | +0.75% | 5.48x |
| 9 | ZEC/USD | 56.569 | 620.09 | +0.13% | 6.25x |
| 10 | PEPE/USD | 48.477 | 3.501e-06 | +0.52% | 2.57x |
| 11 | DOT/USD | 47.880 | 0.5446 | +0.41% | 1.71x |
| 12 | INJ/USD | 43.954 | 4.746 | +0.38% | 1.46x |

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

- Persisted scans: 4352; predictions: 42118; observations: 2631251.
- Matured sampled outcomes across 1/6/24/48h: 123941; gap abstentions: 39398. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49741923631 · **Generation:** 4352 · **Legacy run:** 49741923631
**Main quote time:** 2026-12-16T07:25:31.096386+00:00 · **Legacy report time:** 2026-12-16T07:26:05.493239+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.038 | 95.08 | +0.38% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8167 | 79.22 | +1.10% | 1.81x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 3 | LTC/USD ⭐ | 41.95 | 79.19 | +0.24% | 1.23x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 55.26 | 78.45 | +0.75% | 5.48x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD ⭐ | 23.93 | 75.88 | +0.58% | 1.22x | STRONG 78/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 620.09 | 72.22 | +0.13% | 6.25x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1392.53 | 70.08 | +0.84% | 1.42x | STRONG 90/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD | 63.19 | 68.27 | +0.94% | 0.63x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.501e-06 | 66.06 | +0.52% | 2.57x | STRONG 88/100 | HIGH 55/100 | Watch |
| 10 | CFX/USD | 0.03226 | 64.53 | +1.29% | 0.82x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 11 | DOT/USD ⭐ | 0.5446 | 56.98 | +0.41% | 1.71x | STRONG 83/100 | HIGH 60/100 | Consider small entry |
| 12 | INJ/USD | 4.746 | 50.49 | +0.38% | 1.46x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.818 | 90.96 | +0.38% | 2.00x | 8405 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.93 | 83.38 | +0.58% | 1.22x | 9737 | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD ⭐ | 41.92 | 82.79 | +0.24% | 1.23x | 20520 | STRONG 86/100 | HIGH 62/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.8167 | 78.64 | +1.10% | 1.81x | 4855 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 5 | PONS/USD | 0.1462 | 75.16 | +0.90% | 1.39x | 5366 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 6 | ETH/USD ⭐ | 1391.67 | 66.91 | +0.84% | 1.42x | 42287 | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | DOT/USD ⭐ | 0.5449 | 65.96 | +0.41% | 1.71x | 12753 | STRONG 88/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TAO/USD, TRUMP/USD, LTC/USD, VVV/USD, ETH/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
