# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T15:32:11.013900+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50326091077
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c6ddae7c724d9e7d5c868e2ff1b52e4219cbb14 (atomic ledger/results publication)
**Ledger generation:** 4597 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00839 | 80.365 | 77.728 | +5.27% | +1.45% | 0.54x | 23.8 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.21 | 74.903 | 72.479 | +2.72% | +0.30% | 1.09x | 3.1 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 27.326 | 71.674 | 79.187 | +4.75% | +0.16% | 0.17x | 9.2 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1471.74 | 68.802 | 71.246 | +2.53% | +0.58% | 0.47x | 2.9 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LINK/USD | 7.685 | 68.653 | 71.188 | +3.16% | +0.48% | 0.51x | 6.6 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.07479 | 63.236 | 52.407 | +2.19% | +0.42% | 1.87x | 5.4 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5706 | 62.105 | 69.929 | +2.26% | +0.00% | 0.22x | 1.8 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2825 | 61.999 | 69.352 | +2.36% | -0.01% | 0.27x | 4.4 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0463478 | 59.417 | 59.737 | +1.58% | +0.32% | 0.81x | 6.0 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 45008.7 | 57.168 | 58.404 | +0.52% | +0.57% | 0.59x | 0.5 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002606 | 56.319 | 59.324 | +3.41% | -0.57% | 0.99x | 7.7 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | BNB/USD | 438 | 45.156 | 42.255 | +0.59% | +0.40% | 1.09x | 3.4 | 2026-12-18T15:32:05.045903+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 79.187 | 27.326 | +0.16% | 0.17x |
| 2 | MON/USD | 77.728 | 0.00839 | +1.45% | 0.54x |
| 3 | HYPE/USD | 72.479 | 64.21 | +0.30% | 1.09x |
| 4 | ETH/USD | 71.246 | 1471.74 | +0.58% | 0.47x |
| 5 | LINK/USD | 71.188 | 7.685 | +0.48% | 0.51x |
| 6 | SUI/USD | 69.929 | 0.5706 | +0.00% | 0.22x |
| 7 | NEAR/USD | 69.352 | 2.2825 | -0.01% | 0.27x |
| 8 | XDG/USD | 59.737 | 0.0463478 | +0.32% | 0.81x |
| 9 | PUMP/USD | 59.324 | 0.002606 | -0.57% | 0.99x |
| 10 | XBT/USD | 58.404 | 45008.7 | +0.57% | 0.59x |
| 11 | CC/USD | 52.407 | 0.07479 | +0.42% | 1.87x |
| 12 | BNB/USD | 42.255 | 438 | +0.40% | 1.09x |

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

- Persisted scans: 4597; predictions: 45028; observations: 2778134.
- Matured sampled outcomes across 1/6/24/48h: 134571; gap abstentions: 41578. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50326091077 · **Generation:** 4597 · **Legacy run:** 50326091077
**Main quote time:** 2026-12-18T15:32:11.013900+00:00 · **Legacy report time:** 2026-12-18T15:32:47.586141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00839 | 80.36 | +1.45% | 0.54x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 2 | HYPE/USD ⭐ | 64.21 | 74.90 | +0.30% | 1.09x | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 27.326 | 71.67 | +0.16% | 0.17x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1471.74 | 68.80 | +0.58% | 0.47x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | LINK/USD | 7.685 | 68.65 | +0.48% | 0.51x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD ⭐ | 0.07479 | 63.24 | +0.42% | 1.87x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5706 | 62.11 | +0.00% | 0.22x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.2825 | 62.00 | -0.01% | 0.27x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0463478 | 59.42 | +0.32% | 0.81x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 45008.7 | 57.17 | +0.57% | 0.59x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | PUMP/USD | 0.002606 | 56.32 | -0.57% | 0.99x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | BNB/USD | 438 | 45.16 | +0.40% | 1.09x | MODERATE 58/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.12 | 81.05 | +0.30% | 1.09x | 16363 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | RIVER/USD | 1.0933 | 78.87 | +1.31% | 1.91x | 3294 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 3 | CC/USD ⭐ | 0.07479 | 71.17 | +0.42% | 1.87x | 7552 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
