# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T09:43:52.071525+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48273003262
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6bacc4c1aab67474dc3f1204e24ed766bbe19be9 (atomic ledger/results publication)
**Ledger generation:** 3528 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.43 | 76.000 | 67.271 | +1.87% | +0.10% | 1.82x | 1.7 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 349.03 | 72.714 | 55.086 | +0.63% | +0.53% | 3.17x | 8.3 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | APE/USD | 0.04327 | 64.176 | 68.225 | +7.45% | +0.46% | 0.36x | 18.5 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | XBT/USD | 48158.8 | 63.991 | 67.793 | +1.83% | -0.09% | 0.66x | 0.0 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.08105 | 63.334 | 64.374 | +8.10% | +0.80% | 0.50x | 24.7 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SOL/USD | 60.08 | 54.385 | 58.860 | +0.67% | -0.03% | 0.57x | 1.7 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1436.39 | 53.979 | 58.891 | +0.56% | -0.05% | 0.54x | 0.1 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | BNB/USD | 447.42 | 53.680 | 38.345 | +0.33% | +0.07% | 2.86x | 1.8 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79535 | 53.171 | 61.009 | +0.87% | -0.18% | 0.31x | 0.1 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ICNT/USD | 0.303 | 48.793 | 58.990 | +8.41% | -0.70% | 0.33x | 36.4 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | WEAK 14/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.127855 | 47.685 | 48.520 | +0.26% | -0.21% | 1.02x | 4.6 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TON/USD | 0.758 | 45.270 | 28.951 | +0.40% | +0.26% | 16.30x | 26.4 | 2026-12-09T09:43:45.433544+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 68.225 | 0.04327 | +0.46% | 0.36x |
| 2 | XBT/USD | 67.793 | 48158.8 | -0.09% | 0.66x |
| 3 | HYPE/USD | 67.271 | 60.43 | +0.10% | 1.82x |
| 4 | SYRUP/USD | 64.374 | 0.08105 | +0.80% | 0.50x |
| 5 | XRP/USD | 61.009 | 0.79535 | -0.18% | 0.31x |
| 6 | ICNT/USD | 58.990 | 0.303 | -0.70% | 0.33x |
| 7 | ETH/USD | 58.891 | 1436.39 | -0.05% | 0.54x |
| 8 | SOL/USD | 58.860 | 60.08 | -0.03% | 0.57x |
| 9 | XMR/USD | 55.086 | 349.03 | +0.53% | 3.17x |
| 10 | ADA/USD | 48.520 | 0.127855 | -0.21% | 1.02x |
| 11 | BNB/USD | 38.345 | 447.42 | +0.07% | 2.86x |
| 12 | TON/USD | 28.951 | 0.758 | +0.26% | 16.30x |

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

- Persisted scans: 3528; predictions: 33064; observations: 2138368.
- Matured sampled outcomes across 1/6/24/48h: 93229; gap abstentions: 35797. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48273003262 · **Generation:** 3528 · **Legacy run:** 48273003262
**Main quote time:** 2026-12-09T09:43:52.071525+00:00 · **Legacy report time:** 2026-12-09T09:44:24.517189+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.43 | 76.00 | +0.10% | 1.82x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 349.03 | 72.71 | +0.53% | 3.17x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | APE/USD | 0.04327 | 64.18 | +0.46% | 0.36x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 4 | XBT/USD | 48158.8 | 63.99 | -0.09% | 0.66x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | SYRUP/USD | 0.08105 | 63.33 | +0.80% | 0.50x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 6 | SOL/USD | 60.08 | 54.38 | -0.03% | 0.57x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ETH/USD | 1436.39 | 53.98 | -0.05% | 0.54x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | BNB/USD | 447.42 | 53.68 | +0.07% | 2.86x | STRONG 72/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.79535 | 53.17 | -0.18% | 0.31x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ICNT/USD | 0.303 | 48.79 | -0.70% | 0.33x | WEAK 14/100 | EXTREME 93/100 | Do nothing |
| 11 | ADA/USD | 0.127855 | 47.69 | -0.21% | 1.02x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | TON/USD | 0.758 | 45.27 | +0.26% | 16.30x | MODERATE 68/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1234 | 74.87 | +0.32% | 2.26x | 2407 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.4 | 74.13 | +0.10% | 1.82x | 12957 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
