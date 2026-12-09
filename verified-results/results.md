# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T10:06:27.330427+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48276452893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7f9f980dd118969b8a6e4a82e70328de4b6cda71 (atomic ledger/results publication)
**Ledger generation:** 3530 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.07688 | 88.217 | 78.765 | +9.28% | +1.78% | 1.06x | 28.7 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ETH/USD | 1438.32 | 76.509 | 59.837 | +0.70% | +0.33% | 4.83x | 0.1 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 48319.4 | 70.912 | 70.170 | +2.17% | +0.45% | 0.85x | 0.0 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.0814 | 65.333 | 64.463 | +8.56% | -0.04% | 1.11x | 24.6 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 60.58 | 63.605 | 69.043 | +2.12% | +0.33% | 0.29x | 1.7 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79688 | 62.043 | 62.305 | +1.06% | +0.33% | 0.81x | 0.3 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 60.22 | 61.754 | 60.503 | +0.90% | +0.47% | 0.89x | 1.7 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | APE/USD | 0.0426 | 60.803 | 65.851 | +5.79% | -0.67% | 0.83x | 14.1 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | LTC/USD | 35.13 | 54.258 | 55.663 | +0.54% | +0.34% | 0.69x | 5.7 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ICNT/USD | 0.2977 | 51.909 | 60.301 | +6.51% | -1.20% | 0.76x | 33.8 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | WEAK 21/100 | EXTREME 89/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.127986 | 51.205 | 49.567 | +0.36% | +0.18% | 1.07x | 4.4 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CAP/USD | 0.085451 | 45.932 | 45.821 | +2.48% | +0.16% | 0.93x | 5.0 | 2026-12-09T10:06:19.332211+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 78.765 | 0.07688 | +1.78% | 1.06x |
| 2 | XBT/USD | 70.170 | 48319.4 | +0.45% | 0.85x |
| 3 | HYPE/USD | 69.043 | 60.58 | +0.33% | 0.29x |
| 4 | APE/USD | 65.851 | 0.0426 | -0.67% | 0.83x |
| 5 | SYRUP/USD | 64.463 | 0.0814 | -0.04% | 1.11x |
| 6 | XRP/USD | 62.305 | 0.79688 | +0.33% | 0.81x |
| 7 | SOL/USD | 60.503 | 60.22 | +0.47% | 0.89x |
| 8 | ICNT/USD | 60.301 | 0.2977 | -1.20% | 0.76x |
| 9 | ETH/USD | 59.837 | 1438.32 | +0.33% | 4.83x |
| 10 | LTC/USD | 55.663 | 35.13 | +0.34% | 0.69x |
| 11 | ADA/USD | 49.567 | 0.127986 | +0.18% | 1.07x |
| 12 | CAP/USD | 45.821 | 0.085451 | +0.16% | 0.93x |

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

- Persisted scans: 3530; predictions: 33088; observations: 2139559.
- Matured sampled outcomes across 1/6/24/48h: 93278; gap abstentions: 35821. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48276452893 · **Generation:** 3530 · **Legacy run:** 48276452893
**Main quote time:** 2026-12-09T10:06:27.330427+00:00 · **Legacy report time:** 2026-12-09T10:07:04.836816+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.07688 | 88.22 | +1.78% | 1.06x | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |
| 2 | ETH/USD ⭐ | 1438.32 | 76.51 | +0.33% | 4.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 48319.4 | 70.91 | +0.45% | 0.85x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | SYRUP/USD | 0.0814 | 65.33 | -0.04% | 1.11x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 5 | HYPE/USD | 60.58 | 63.60 | +0.33% | 0.29x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | XRP/USD | 0.79688 | 62.04 | +0.33% | 0.81x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 60.22 | 61.75 | +0.47% | 0.89x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | APE/USD | 0.0426 | 60.80 | -0.67% | 0.83x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | LTC/USD | 35.13 | 54.26 | +0.34% | 0.69x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | ICNT/USD | 0.2977 | 51.91 | -1.20% | 0.76x | WEAK 21/100 | EXTREME 89/100 | Do nothing |
| 11 | ADA/USD | 0.127986 | 51.20 | +0.18% | 1.07x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 12 | CAP/USD | 0.085451 | 45.93 | +0.16% | 0.93x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1440.03 | 67.32 | +0.33% | 4.83x | 45759 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | W/USD | 0.007275 | 66.70 | +1.52% | 2.96x | 1729 | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 3 | XMR/USD | 350.49 | 65.56 | +0.19% | 2.86x | 8888 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
