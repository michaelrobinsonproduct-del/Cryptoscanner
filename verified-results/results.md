# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T17:31:13.828763+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52144668299
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 141981c71af3d09e1e00eaf3a5237a60cba64041 (atomic ledger/results publication)
**Ledger generation:** 5592 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003347 | 74.550 | 74.013 | +6.97% | +0.24% | 0.93x | 12.0 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ZEC/USD | 810.06 | 73.470 | 58.309 | +0.80% | +0.03% | 12.18x | 4.6 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03964 | 65.265 | 64.471 | +3.39% | +0.76% | 0.70x | 2.5 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 60.53 | 64.958 | 61.300 | +1.02% | -0.08% | 1.41x | 1.7 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49869.8 | 63.690 | 63.108 | +1.16% | -0.04% | 1.08x | 0.0 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 6 | UNI/USD | 4.5826 | 62.799 | 47.154 | +0.85% | +0.13% | 10.48x | 5.5 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1596.37 | 60.189 | 63.064 | +1.16% | +0.05% | 0.69x | 0.1 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 392.68 | 59.177 | 58.124 | +0.92% | -0.30% | 1.26x | 6.6 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.71172 | 52.428 | 54.570 | +3.28% | -0.17% | 0.87x | 23.2 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | LTC/USD | 42.55 | 43.989 | 49.930 | +0.88% | +0.07% | 0.37x | 4.7 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | STRK/USD | 0.06127 | 36.283 | 37.061 | +0.43% | +0.15% | 0.85x | 9.8 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | WEAK 38/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5726 | 35.265 | 44.059 | +0.42% | +0.09% | 0.08x | 3.5 | 2026-12-27T17:31:07.078799+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 74.013 | 0.003347 | +0.24% | 0.93x |
| 2 | NIGHT/USD | 64.471 | 0.03964 | +0.76% | 0.70x |
| 3 | XBT/USD | 63.108 | 49869.8 | -0.04% | 1.08x |
| 4 | ETH/USD | 63.064 | 1596.37 | +0.05% | 0.69x |
| 5 | SOL/USD | 61.300 | 60.53 | -0.08% | 1.41x |
| 6 | ZEC/USD | 58.309 | 810.06 | +0.03% | 12.18x |
| 7 | XMR/USD | 58.124 | 392.68 | -0.30% | 1.26x |
| 8 | DGAI/USD | 54.570 | 0.71172 | -0.17% | 0.87x |
| 9 | LTC/USD | 49.930 | 42.55 | +0.07% | 0.37x |
| 10 | UNI/USD | 47.154 | 4.5826 | +0.13% | 10.48x |
| 11 | SUI/USD | 44.059 | 0.5726 | +0.09% | 0.08x |
| 12 | STRK/USD | 37.061 | 0.06127 | +0.15% | 0.85x |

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

- Persisted scans: 5592; predictions: 53976; observations: 3376863.
- Matured sampled outcomes across 1/6/24/48h: 163704; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52144668299 · **Generation:** 5592 · **Legacy run:** 52144668299
**Main quote time:** 2026-12-27T17:31:13.828763+00:00 · **Legacy report time:** 2026-12-27T17:31:40.364025+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003347 | 74.55 | +0.24% | 0.93x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 2 | ZEC/USD | 810.06 | 73.47 | +0.03% | 12.18x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.03964 | 65.27 | +0.76% | 0.70x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 60.53 | 64.96 | -0.08% | 1.41x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 49869.8 | 63.69 | -0.04% | 1.08x | WEAK 42/100 | HIGH 68/100 | Watch |
| 6 | UNI/USD ⭐ | 4.5826 | 62.80 | +0.13% | 10.48x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1596.37 | 60.19 | +0.05% | 0.69x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 392.68 | 59.18 | -0.30% | 1.26x | WEAK 40/100 | HIGH 61/100 | Watch |
| 9 | DGAI/USD | 0.71172 | 52.43 | -0.17% | 0.87x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | LTC/USD | 42.55 | 43.99 | +0.07% | 0.37x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 11 | STRK/USD | 0.06127 | 36.28 | +0.15% | 0.85x | WEAK 38/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5726 | 35.26 | +0.09% | 0.08x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.5826 | 56.96 | +0.13% | 10.48x | 6418 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
