# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T03:54:07.510634+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47262039830
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 28c7bba5f7ec89c384ac7a114d12f8a7b4b36160 (atomic ledger/results publication)
**Ledger generation:** 2947 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09636 | 60.768 | 69.691 | +2.54% | -1.46% | 0.84x | 6.2 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 2 | CT/USD | 0.1458 | 53.370 | 41.465 | +2.82% | -0.62% | 2.89x | 20.6 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5741 | 42.501 | 47.042 | +1.16% | +0.20% | 0.45x | 19.1 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | WIF/USD | 0.1361 | 34.646 | 30.630 | +0.81% | -0.66% | 1.73x | 14.7 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.8211 | 31.394 | 39.590 | +0.32% | -0.84% | 0.60x | 8.6 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | POL/USD | 0.06858 | 30.811 | 34.117 | +0.50% | +0.19% | 0.57x | 8.8 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TRIA/USD | 0.00254 | 27.290 | 23.563 | +1.24% | +0.79% | 0.98x | 31.6 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | BILL/USD | 0.004419 | 20.869 | 28.171 | +0.41% | -0.45% | 0.49x | 20.4 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | RIVER/USD | 0.8516 | 13.573 | 20.604 | +0.59% | -1.06% | 0.83x | 36.8 | 2026-12-04T03:54:01.357801+00:00 | Not calibrated | WEAK 0/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.691 | 0.09636 | -1.46% | 0.84x |
| 2 | PEARL/USD | 47.042 | 1.5741 | +0.20% | 0.45x |
| 3 | CT/USD | 41.465 | 0.1458 | -0.62% | 2.89x |
| 4 | TRUMP/USD | 39.590 | 0.8211 | -0.84% | 0.60x |
| 5 | POL/USD | 34.117 | 0.06858 | +0.19% | 0.57x |
| 6 | WIF/USD | 30.630 | 0.1361 | -0.66% | 1.73x |
| 7 | BILL/USD | 28.171 | 0.004419 | -0.45% | 0.49x |
| 8 | TRIA/USD | 23.563 | 0.00254 | +0.79% | 0.98x |
| 9 | RIVER/USD | 20.604 | 0.8516 | -1.06% | 0.83x |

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

- Persisted scans: 2947; predictions: 26998; observations: 1787684.
- Matured sampled outcomes across 1/6/24/48h: 74285; gap abstentions: 29169. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47262039830 · **Generation:** 2947 · **Legacy run:** 47262039830
**Main quote time:** 2026-12-04T03:54:07.510634+00:00 · **Legacy report time:** 2026-12-04T03:54:57.335317+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09636 | 60.77 | -1.46% | 0.84x | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing |
| 2 | CT/USD | 0.1458 | 53.37 | -0.62% | 2.89x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 3 | PEARL/USD | 1.5741 | 42.50 | +0.20% | 0.45x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 4 | WIF/USD | 0.1361 | 34.65 | -0.66% | 1.73x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | TRUMP/USD | 0.8211 | 31.39 | -0.84% | 0.60x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | POL/USD | 0.06858 | 30.81 | +0.19% | 0.57x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 7 | TRIA/USD | 0.00254 | 27.29 | +0.79% | 0.98x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 8 | BILL/USD | 0.004419 | 20.87 | -0.45% | 0.49x | WEAK 5/100 | EXTREME 93/100 | Do nothing |
| 9 | RIVER/USD | 0.8516 | 13.57 | -1.06% | 0.83x | WEAK 0/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
