# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T01:41:02.485015+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47593772749
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2d31d474f07e0f59e432a273faf09f3ec5518442 (atomic ledger/results publication)
**Ledger generation:** 3186 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06991 | 105.422 | 84.272 | +10.04% | +2.39% | 1.92x | 31.5 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.067e-06 | 84.274 | 64.837 | +2.03% | +0.89% | 4.94x | 3.3 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 58.19 | 76.740 | 74.441 | +2.90% | +0.22% | 1.12x | 1.7 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0451255 | 76.611 | 62.935 | +1.43% | +0.12% | 2.31x | 4.1 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.424 | 73.122 | 62.317 | +1.44% | +0.33% | 1.91x | 3.7 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.74302 | 68.277 | 60.372 | +0.81% | +0.05% | 1.77x | 0.5 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LTC/USD | 32.37 | 67.380 | 56.277 | +0.40% | -0.06% | 2.14x | 3.1 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 58.94 | 66.601 | 55.806 | +0.36% | -0.84% | 17.39x | 3.4 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 252.76 | 64.859 | 65.634 | +2.11% | -0.82% | 1.33x | 8.3 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.07038 | 62.674 | 58.810 | +1.63% | +0.64% | 1.06x | 1.4 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 43398.9 | 60.782 | 61.026 | +0.86% | -0.04% | 1.00x | 0.0 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 12 | TRX/USD | 0.255719 | 60.371 | 56.636 | +0.39% | +0.10% | 1.32x | 1.1 | 2026-12-06T01:40:55.263331+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 84.272 | 0.06991 | +2.39% | 1.92x |
| 2 | SOL/USD | 74.441 | 58.19 | +0.22% | 1.12x |
| 3 | XMR/USD | 65.634 | 252.76 | -0.82% | 1.33x |
| 4 | PEPE/USD | 64.837 | 3.067e-06 | +0.89% | 4.94x |
| 5 | XDG/USD | 62.935 | 0.0451255 | +0.12% | 2.31x |
| 6 | AVAX/USD | 62.317 | 5.424 | +0.33% | 1.91x |
| 7 | XBT/USD | 61.026 | 43398.9 | -0.04% | 1.00x |
| 8 | XRP/USD | 60.372 | 0.74302 | +0.05% | 1.77x |
| 9 | CC/USD | 58.810 | 0.07038 | +0.64% | 1.06x |
| 10 | TRX/USD | 56.636 | 0.255719 | +0.10% | 1.32x |
| 11 | LTC/USD | 56.277 | 32.37 | -0.06% | 2.14x |
| 12 | HYPE/USD | 55.806 | 58.94 | -0.84% | 17.39x |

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

- Persisted scans: 3186; predictions: 29193; observations: 1932248.
- Matured sampled outcomes across 1/6/24/48h: 81508; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 449 (sampled only; not a success-rate estimate).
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

**Writer:** 47593772749 · **Generation:** 3186 · **Legacy run:** 47593772749
**Main quote time:** 2026-12-06T01:41:02.485015+00:00 · **Legacy report time:** 2026-12-06T01:41:35.184383+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06991 | 105.42 | +2.39% | 1.92x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.067e-06 | 84.27 | +0.89% | 4.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.19 | 76.74 | +0.22% | 1.12x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0451255 | 76.61 | +0.12% | 2.31x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | AVAX/USD | 5.424 | 73.12 | +0.33% | 1.91x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.74302 | 68.28 | +0.05% | 1.77x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD | 32.37 | 67.38 | -0.06% | 2.14x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 58.94 | 66.60 | -0.84% | 17.39x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 252.76 | 64.86 | -0.82% | 1.33x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 10 | CC/USD ⭐ | 0.07038 | 62.67 | +0.64% | 1.06x | STRONG 76/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 43398.9 | 60.78 | -0.04% | 1.00x | WEAK 35/100 | HIGH 68/100 | Watch |
| 12 | TRX/USD | 0.255719 | 60.37 | +0.10% | 1.32x | MODERATE 65/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06991 | 95.85 | +2.39% | 1.92x | 24419 | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.22 | 81.71 | +0.22% | 1.12x | 80137 | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0451255 | 74.00 | +0.12% | 2.31x | 27979 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.067e-06 | 72.32 | +0.89% | 4.94x | 10701 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.07038 | 63.94 | +0.64% | 1.06x | 9032 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, PEPE/USD, SOL/USD, XDG/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
