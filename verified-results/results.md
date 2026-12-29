# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T18:03:25.391908+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52580629374
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6f0345215285a4ee5fe740e7f611da32b83a564e (atomic ledger/results publication)
**Ledger generation:** 5834 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11399 | 100.359 | 92.104 | +6.92% | -1.35% | 32.36x | 15.8 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 857.27 | 90.703 | 86.851 | +4.93% | +0.49% | 1.14x | 5.3 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06071 | 80.920 | 83.168 | +11.39% | -1.27% | 1.41x | 13.2 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | ZRX/USD | 0.06534 | 80.100 | 67.669 | +7.73% | -0.23% | 2.36x | 19.9 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | GENIUS/USD | 0.2061 | 80.024 | 58.888 | +8.87% | +1.23% | 3.44x | 33.8 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | CC/USD | 0.09152 | 71.559 | 66.386 | +3.41% | -0.02% | 1.53x | 6.6 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.3912 | 65.180 | 50.180 | +2.44% | +0.00% | 6.37x | 7.2 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2618 | 62.505 | 69.105 | +2.52% | -0.25% | 0.47x | 7.1 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | CAP/USD | 0.10427 | 56.330 | 64.437 | +4.49% | +0.19% | 0.09x | 0.1 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | LTC/USD | 40.03 | 54.845 | 57.383 | +0.53% | -0.03% | 0.76x | 2.5 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XMR/USD | 395.1 | 51.090 | 46.860 | +0.48% | -0.38% | 1.61x | 5.3 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003284 | 49.079 | 58.533 | +3.56% | -0.78% | 0.45x | 12.2 | 2026-12-29T18:03:16.091152+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.104 | 0.11399 | -1.35% | 32.36x |
| 2 | ZEC/USD | 86.851 | 857.27 | +0.49% | 1.14x |
| 3 | STRK/USD | 83.168 | 0.06071 | -1.27% | 1.41x |
| 4 | NEAR/USD | 69.105 | 2.2618 | -0.25% | 0.47x |
| 5 | ZRX/USD | 67.669 | 0.06534 | -0.23% | 2.36x |
| 6 | CC/USD | 66.386 | 0.09152 | -0.02% | 1.53x |
| 7 | CAP/USD | 64.437 | 0.10427 | +0.19% | 0.09x |
| 8 | GENIUS/USD | 58.888 | 0.2061 | +1.23% | 3.44x |
| 9 | PENGU/USD | 58.533 | 0.003284 | -0.78% | 0.45x |
| 10 | LTC/USD | 57.383 | 40.03 | -0.03% | 0.76x |
| 11 | PEARL/USD | 50.180 | 1.3912 | +0.00% | 6.37x |
| 12 | XMR/USD | 46.860 | 395.1 | -0.38% | 1.61x |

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

- Persisted scans: 5834; predictions: 56079; observations: 3523180.
- Matured sampled outcomes across 1/6/24/48h: 170745; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52580629374 · **Generation:** 5834 · **Legacy run:** 52580629374
**Main quote time:** 2026-12-29T18:03:25.391908+00:00 · **Legacy report time:** 2026-12-29T18:04:03.185974+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11399 | 100.36 | -1.35% | 32.36x | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | ZEC/USD ⭐ | 857.27 | 90.70 | +0.49% | 1.14x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD | 0.06071 | 80.92 | -1.27% | 1.41x | MODERATE 55/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | ZRX/USD | 0.06534 | 80.10 | -0.23% | 2.36x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 5 | GENIUS/USD | 0.2061 | 80.02 | +1.23% | 3.44x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 6 | CC/USD | 0.09152 | 71.56 | -0.02% | 1.53x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | PEARL/USD | 1.3912 | 65.18 | +0.00% | 6.37x | STRONG 78/100 | HIGH 60/100 | Watch |
| 8 | NEAR/USD | 2.2618 | 62.50 | -0.25% | 0.47x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | CAP/USD | 0.10427 | 56.33 | +0.19% | 0.09x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 10 | LTC/USD | 40.03 | 54.84 | -0.03% | 0.76x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | XMR/USD | 395.1 | 51.09 | -0.38% | 1.61x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | PENGU/USD | 0.003284 | 49.08 | -0.78% | 0.45x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 854.55 | 93.37 | +0.49% | 1.14x | 38217 | STRONG 92/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
