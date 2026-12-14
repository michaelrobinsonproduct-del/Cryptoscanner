# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T02:41:28.762292+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49199351394
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 163ca590bc672e61bb191d03d3600ecf519d98d6 (atomic ledger/results publication)
**Ledger generation:** 4063 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TIA/USD | 0.247 | 81.709 | 55.699 | +4.97% | +2.20% | 5.48x | 20.3 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1053 | 74.924 | 59.219 | +4.57% | +1.84% | 1.65x | 19.0 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.79063 | 71.059 | 59.948 | +0.72% | +0.32% | 1.95x | 0.1 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.559 | 68.224 | 66.257 | +2.11% | +0.95% | 0.72x | 7.0 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ADA/USD | 0.126176 | 67.618 | 49.899 | +2.01% | +0.54% | 7.77x | 6.0 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04009 | 66.749 | 53.931 | +4.37% | +1.80% | 1.38x | 22.5 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ETH/USD | 1481.78 | 64.031 | 60.449 | +0.86% | +0.42% | 1.15x | 1.1 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.691e-06 | 63.293 | 48.429 | +1.99% | -0.03% | 4.04x | 5.4 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04808 | 61.049 | 43.332 | +1.84% | +0.54% | 2.54x | 4.2 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XBT/USD | 47789.6 | 55.728 | 58.214 | +0.46% | +0.32% | 0.59x | 0.0 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 57.85 | 53.869 | 59.255 | +0.73% | +0.50% | 0.21x | 1.7 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LTC/USD | 40.35 | 49.985 | 56.206 | +0.82% | +0.25% | 0.25x | 5.0 | 2026-12-14T02:41:22.018597+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 66.257 | 2.559 | +0.95% | 0.72x |
| 2 | ETH/USD | 60.449 | 1481.78 | +0.42% | 1.15x |
| 3 | XRP/USD | 59.948 | 0.79063 | +0.32% | 1.95x |
| 4 | SOL/USD | 59.255 | 57.85 | +0.50% | 0.21x |
| 5 | ENA/USD | 59.219 | 0.1053 | +1.84% | 1.65x |
| 6 | XBT/USD | 58.214 | 47789.6 | +0.32% | 0.59x |
| 7 | LTC/USD | 56.206 | 40.35 | +0.25% | 0.25x |
| 8 | TIA/USD | 55.699 | 0.247 | +2.20% | 5.48x |
| 9 | STRK/USD | 53.931 | 0.04009 | +1.80% | 1.38x |
| 10 | ADA/USD | 49.899 | 0.126176 | +0.54% | 7.77x |
| 11 | PEPE/USD | 48.429 | 3.691e-06 | -0.03% | 4.04x |
| 12 | HBAR/USD | 43.332 | 0.04808 | +0.54% | 2.54x |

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

- Persisted scans: 4063; predictions: 38954; observations: 2458282.
- Matured sampled outcomes across 1/6/24/48h: 115173; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49199351394 · **Generation:** 4063 · **Legacy run:** 49199351394
**Main quote time:** 2026-12-14T02:41:28.762292+00:00 · **Legacy report time:** 2026-12-14T02:42:25.987619+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TIA/USD ⭐ | 0.247 | 81.71 | +2.20% | 5.48x | STRONG 96/100 | VERY_HIGH 79/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1053 | 74.92 | +1.84% | 1.65x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.79063 | 71.06 | +0.32% | 1.95x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.559 | 68.22 | +0.95% | 0.72x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | ADA/USD ⭐ | 0.126176 | 67.62 | +0.54% | 7.77x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD ⭐ | 0.04009 | 66.75 | +1.80% | 1.38x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 7 | ETH/USD ⭐ | 1481.78 | 64.03 | +0.42% | 1.15x | STRONG 77/100 | HIGH 62/100 | Watch |
| 8 | PEPE/USD | 3.691e-06 | 63.29 | -0.03% | 4.04x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | HBAR/USD ⭐ | 0.04808 | 61.05 | +0.54% | 2.54x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 10 | XBT/USD | 47789.6 | 55.73 | +0.32% | 0.59x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 57.85 | 53.87 | +0.50% | 0.21x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | LTC/USD | 40.35 | 49.99 | +0.25% | 0.25x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04009 | 79.65 | +1.80% | 1.38x | 3269 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1054 | 75.91 | +1.84% | 1.65x | 1888 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 3 | TIA/USD ⭐ | 0.2467 | 73.16 | +2.20% | 5.48x | 1191 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | DOT/USD | 0.5699 | 67.95 | +1.21% | 1.03x | 8895 | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79154 | 66.49 | +0.32% | 1.95x | 15635 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.126397 | 63.23 | +0.54% | 7.77x | 3463 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | HBAR/USD ⭐ | 0.04808 | 61.68 | +0.54% | 2.54x | 2329 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1482.95 | 57.57 | +0.42% | 1.15x | 30415 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TIA/USD, ENA/USD, XRP/USD, ADA/USD, STRK/USD, ETH/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
