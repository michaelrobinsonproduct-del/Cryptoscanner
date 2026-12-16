# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T19:20:28.784082+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49881877801
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 616275de5a89dcf46768f5adb06c100cad2b2c54 (atomic ledger/results publication)
**Ledger generation:** 4413 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.63e-06 | 90.905 | 80.007 | +5.00% | -0.82% | 6.20x | 5.5 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1007 | 87.016 | 71.519 | +4.46% | +0.10% | 2.92x | 9.9 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZRO/USD | 0.642 | 85.699 | 65.187 | +6.47% | +1.10% | 5.80x | 31.2 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | TAO/USD | 150.0745 | 81.548 | 78.557 | +3.92% | +0.10% | 1.25x | 7.8 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.06107 | 79.382 | 65.851 | +5.00% | -0.29% | 4.36x | 13.1 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FIL/USD | 0.3898 | 69.314 | 55.594 | +3.92% | -0.26% | 10.27x | 7.7 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.5982 | 65.023 | 59.232 | +4.57% | +0.44% | 1.36x | 11.3 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 8 | WLD/USD | 0.1973 | 64.711 | 69.934 | +5.96% | -1.65% | 1.30x | 10.1 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.024529 | 62.061 | 69.650 | +8.17% | -0.27% | 0.38x | 12.6 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 62.93 | 61.905 | 64.362 | +1.45% | -0.62% | 1.06x | 1.6 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.556 | 60.187 | 46.085 | +1.20% | -0.18% | 3.85x | 5.4 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ZEC/USD | 626.08 | 57.750 | 63.223 | +1.47% | -0.11% | 0.51x | 4.2 | 2026-12-16T19:20:19.614463+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 80.007 | 3.63e-06 | -0.82% | 6.20x |
| 2 | TAO/USD | 78.557 | 150.0745 | +0.10% | 1.25x |
| 3 | ENA/USD | 71.519 | 0.1007 | +0.10% | 2.92x |
| 4 | WLD/USD | 69.934 | 0.1973 | -1.65% | 1.30x |
| 5 | SENT/USD | 69.650 | 0.024529 | -0.27% | 0.38x |
| 6 | FARTCOIN/USD | 65.851 | 0.06107 | -0.29% | 4.36x |
| 7 | ZRO/USD | 65.187 | 0.642 | +1.10% | 5.80x |
| 8 | HYPE/USD | 64.362 | 62.93 | -0.62% | 1.06x |
| 9 | ZEC/USD | 63.223 | 626.08 | -0.11% | 0.51x |
| 10 | PIEVERSE/USD | 59.232 | 4.5982 | +0.44% | 1.36x |
| 11 | FIL/USD | 55.594 | 0.3898 | -0.26% | 10.27x |
| 12 | AVAX/USD | 46.085 | 5.556 | -0.18% | 3.85x |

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

- Persisted scans: 4413; predictions: 42841; observations: 2667866.
- Matured sampled outcomes across 1/6/24/48h: 126083; gap abstentions: 40251. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49881877801 · **Generation:** 4413 · **Legacy run:** 49881877801
**Main quote time:** 2026-12-16T19:20:28.784082+00:00 · **Legacy report time:** 2026-12-16T19:21:00.890469+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.63e-06 | 90.91 | -0.82% | 6.20x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1007 | 87.02 | +0.10% | 2.92x | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | ZRO/USD ⭐ | 0.642 | 85.70 | +1.10% | 5.80x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 4 | TAO/USD ⭐ | 150.0745 | 81.55 | +0.10% | 1.25x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | FARTCOIN/USD | 0.06107 | 79.38 | -0.29% | 4.36x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 6 | FIL/USD | 0.3898 | 69.31 | -0.26% | 10.27x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | PIEVERSE/USD ⭐ | 4.5982 | 65.02 | +0.44% | 1.36x | STRONG 83/100 | HIGH 66/100 | Watch |
| 8 | WLD/USD | 0.1973 | 64.71 | -1.65% | 1.30x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SENT/USD | 0.024529 | 62.06 | -0.27% | 0.38x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 10 | HYPE/USD | 62.93 | 61.90 | -0.62% | 1.06x | WEAK 41/100 | HIGH 68/100 | Watch |
| 11 | AVAX/USD | 5.556 | 60.19 | -0.18% | 3.85x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | ZEC/USD | 626.08 | 57.75 | -0.11% | 0.51x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.101 | 87.16 | +0.10% | 2.92x | 5070 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD ⭐ | 149.974 | 85.31 | +0.10% | 1.25x | 8054 | STRONG 78/100 | HIGH 62/100 | Watch |
| 3 | ZRO/USD ⭐ | 0.643 | 75.82 | +1.10% | 5.80x | 1564 | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 4 | PIEVERSE/USD ⭐ | 4.5982 | 74.50 | +0.44% | 1.36x | 2721 | STRONG 92/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ENA/USD, ZRO/USD, TAO/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
