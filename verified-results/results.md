# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T20:06:34.768287+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50672868602
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 44fe09ff3eeecd9f46c990b997f7e873ca9d6295 (atomic ledger/results publication)
**Ledger generation:** 4813 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.936 | 91.304 | 95.305 | +11.76% | +0.80% | 0.20x | 9.4 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11367 | 80.460 | 84.716 | +8.80% | +0.46% | 0.34x | 15.0 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6624 | 79.927 | 70.008 | +10.33% | +0.05% | 1.97x | 15.1 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | STRONG 70/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5351 | 70.833 | 63.019 | +4.96% | +0.48% | 1.54x | 11.7 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | PIEVERSE/USD | 3.8558 | 69.347 | 71.786 | +7.24% | -0.54% | 1.03x | 14.3 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04056 | 67.462 | 69.059 | +3.97% | -0.42% | 1.05x | 2.5 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XMR/USD | 385.45 | 61.445 | 58.691 | +1.34% | -0.01% | 1.28x | 11.4 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | WEAK 36/100 | HIGH 67/100 | Watch | WATCH |
| 8 | APR/USD | 0.02305 | 59.482 | 69.715 | +9.09% | -0.47% | 0.21x | 13.0 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.133993 | 57.088 | 42.835 | +0.32% | -0.15% | 6.69x | 4.3 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HYPE/USD | 67.21 | 53.391 | 61.836 | +1.08% | +0.19% | 0.06x | 1.5 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 44.06 | 48.940 | 51.667 | +0.55% | +0.02% | 0.72x | 4.5 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | VET/USD | 0.004617 | 26.289 | 33.496 | +1.21% | +0.30% | 0.13x | 15.2 | 2026-12-20T20:06:26.673433+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.305 | 31.936 | +0.80% | 0.20x |
| 2 | ALGO/USD | 84.716 | 0.11367 | +0.46% | 0.34x |
| 3 | PIEVERSE/USD | 71.786 | 3.8558 | -0.54% | 1.03x |
| 4 | PROS/USD | 70.008 | 0.6624 | +0.05% | 1.97x |
| 5 | APR/USD | 69.715 | 0.02305 | -0.47% | 0.21x |
| 6 | NIGHT/USD | 69.059 | 0.04056 | -0.42% | 1.05x |
| 7 | PEARL/USD | 63.019 | 1.5351 | +0.48% | 1.54x |
| 8 | HYPE/USD | 61.836 | 67.21 | +0.19% | 0.06x |
| 9 | XMR/USD | 58.691 | 385.45 | -0.01% | 1.28x |
| 10 | LTC/USD | 51.667 | 44.06 | +0.02% | 0.72x |
| 11 | ADA/USD | 42.835 | 0.133993 | -0.15% | 6.69x |
| 12 | VET/USD | 33.496 | 0.004617 | +0.30% | 0.13x |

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

- Persisted scans: 4813; predictions: 47349; observations: 2908185.
- Matured sampled outcomes across 1/6/24/48h: 139855; gap abstentions: 46038. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50672868602 · **Generation:** 4813 · **Legacy run:** 50672868602
**Main quote time:** 2026-12-20T20:06:34.768287+00:00 · **Legacy report time:** 2026-12-20T20:07:02.885458+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.936 | 91.30 | +0.80% | 0.20x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.11367 | 80.46 | +0.46% | 0.34x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 3 | PROS/USD | 0.6624 | 79.93 | +0.05% | 1.97x | STRONG 70/100 | HIGH 66/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.5351 | 70.83 | +0.48% | 1.54x | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 5 | PIEVERSE/USD | 3.8558 | 69.35 | -0.54% | 1.03x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 6 | NIGHT/USD | 0.04056 | 67.46 | -0.42% | 1.05x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | XMR/USD | 385.45 | 61.44 | -0.01% | 1.28x | WEAK 36/100 | HIGH 67/100 | Watch |
| 8 | APR/USD | 0.02305 | 59.48 | -0.47% | 0.21x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 9 | ADA/USD | 0.133993 | 57.09 | -0.15% | 6.69x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | HYPE/USD | 67.21 | 53.39 | +0.19% | 0.06x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 44.06 | 48.94 | +0.02% | 0.72x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | VET/USD | 0.004617 | 26.29 | +0.30% | 0.13x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5347 | 76.09 | +0.48% | 1.54x | 5091 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
