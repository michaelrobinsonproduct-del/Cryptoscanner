# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T11:59:22.714921+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52104059472
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 420f0d56b6ea9cfd1b1a9523dedf91304b4ef11b (atomic ledger/results publication)
**Ledger generation:** 5569 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49978.2 | 82.305 | 64.647 | +1.38% | +0.53% | 3.90x | 0.0 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 60.5 | 78.195 | 60.123 | +0.97% | +0.61% | 2.85x | 3.3 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.11084 | 77.676 | 69.038 | +4.41% | -0.37% | 2.05x | 10.8 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ZEC/USD | 808.89 | 75.758 | 56.728 | +0.65% | +0.81% | 3.73x | 5.7 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.80751 | 74.888 | 57.570 | +0.43% | +0.46% | 8.16x | 0.9 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | STRK/USD | 0.06297 | 71.863 | 56.149 | +3.21% | +0.14% | 2.52x | 9.5 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1597.22 | 67.777 | 62.407 | +1.21% | +0.44% | 1.32x | 2.1 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XMR/USD | 390.92 | 65.440 | 54.674 | +0.47% | +0.54% | 1.81x | 7.2 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0489948 | 55.892 | 37.819 | +0.26% | +0.61% | 3.66x | 0.5 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XLM/USD | 0.116075 | 55.120 | 42.598 | +0.50% | +0.29% | 2.10x | 3.1 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 470.97 | 54.913 | 37.908 | +0.93% | +0.40% | 5.30x | 2.8 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5765 | 54.736 | 48.817 | +1.10% | +0.61% | 1.29x | 1.7 | 2026-12-27T11:59:14.983690+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.038 | 0.11084 | -0.37% | 2.05x |
| 2 | XBT/USD | 64.647 | 49978.2 | +0.53% | 3.90x |
| 3 | ETH/USD | 62.407 | 1597.22 | +0.44% | 1.32x |
| 4 | SOL/USD | 60.123 | 60.5 | +0.61% | 2.85x |
| 5 | XRP/USD | 57.570 | 0.80751 | +0.46% | 8.16x |
| 6 | ZEC/USD | 56.728 | 808.89 | +0.81% | 3.73x |
| 7 | STRK/USD | 56.149 | 0.06297 | +0.14% | 2.52x |
| 8 | XMR/USD | 54.674 | 390.92 | +0.54% | 1.81x |
| 9 | SUI/USD | 48.817 | 0.5765 | +0.61% | 1.29x |
| 10 | XLM/USD | 42.598 | 0.116075 | +0.29% | 2.10x |
| 11 | BNB/USD | 37.908 | 470.97 | +0.40% | 5.30x |
| 12 | XDG/USD | 37.819 | 0.0489948 | +0.61% | 3.66x |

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

- Persisted scans: 5569; predictions: 53704; observations: 3362971.
- Matured sampled outcomes across 1/6/24/48h: 162768; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52104059472 · **Generation:** 5569 · **Legacy run:** 52104059472
**Main quote time:** 2026-12-27T11:59:22.714921+00:00 · **Legacy report time:** 2026-12-27T11:59:56.820567+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49978.2 | 82.31 | +0.53% | 3.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.5 | 78.19 | +0.61% | 2.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.11084 | 77.68 | -0.37% | 2.05x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | ZEC/USD ⭐ | 808.89 | 75.76 | +0.81% | 3.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.80751 | 74.89 | +0.46% | 8.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD ⭐ | 0.06297 | 71.86 | +0.14% | 2.52x | STRONG 91/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1597.22 | 67.78 | +0.44% | 1.32x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | XMR/USD | 390.92 | 65.44 | +0.54% | 1.81x | STRONG 78/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0489948 | 55.89 | +0.61% | 3.66x | STRONG 83/100 | HIGH 60/100 | Watch |
| 10 | XLM/USD | 0.116075 | 55.12 | +0.29% | 2.10x | STRONG 83/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 470.97 | 54.91 | +0.40% | 5.30x | STRONG 82/100 | HIGH 60/100 | Watch |
| 12 | SUI/USD ⭐ | 0.5765 | 54.74 | +0.61% | 1.29x | STRONG 72/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49985.1 | 78.28 | +0.53% | 3.90x | 109738 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.06312 | 75.06 | +0.14% | 2.52x | 6421 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 60.52 | 69.94 | +0.61% | 2.85x | 22129 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1597.23 | 68.99 | +0.44% | 1.32x | 28000 | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.8078 | 64.74 | +0.46% | 8.16x | 13702 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD ⭐ | 808.84 | 62.76 | +0.81% | 3.73x | 14061 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD ⭐ | 0.5767 | 57.36 | +0.61% | 1.29x | 3492 | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.89118 | 55.19 | +0.47% | 13.95x | 2942 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, SOL/USD, ZEC/USD, XRP/USD, STRK/USD, ETH/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
