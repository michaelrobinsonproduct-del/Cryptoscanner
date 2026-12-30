# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T01:08:56.112568+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52651343405
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ebf84668a4a83a40dc7dfa60834717866b5acee7 (atomic ledger/results publication)
**Ledger generation:** 5876 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 179.8359 | 75.939 | 61.560 | +1.53% | -0.12% | 3.84x | 8.2 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09243 | 72.958 | 72.066 | +3.18% | +0.82% | 0.68x | 1.1 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | VVV/USD | 35.829 | 67.949 | 54.113 | +0.49% | -0.23% | 2.76x | 8.6 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05981 | 66.581 | 47.710 | +1.93% | +0.77% | 4.30x | 23.4 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 5 | UNI/USD | 4.5468 | 65.562 | 51.001 | +0.75% | -0.09% | 3.26x | 5.5 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04125 | 53.529 | 52.272 | +1.08% | -0.55% | 1.40x | 2.4 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3175 | 50.117 | 64.293 | +1.67% | -1.75% | 0.46x | 4.8 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | XMR/USD | 398.3 | 42.244 | 45.023 | +0.55% | -0.25% | 0.85x | 6.5 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | RIVER/USD | 1.6507 | 38.630 | 30.609 | +0.42% | -1.40% | 2.72x | 11.5 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.00329 | 36.175 | 38.812 | +0.40% | -1.05% | 1.26x | 12.2 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 11 | ZAMA/USD | 0.03127 | 35.603 | 40.977 | +1.72% | +0.74% | 0.09x | 6.4 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | FLR/USD | 0.003738 | 26.961 | 28.501 | +0.32% | -0.27% | 0.98x | 10.7 | 2026-12-30T01:08:50.796741+00:00 | Not calibrated | WEAK 13/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 72.066 | 0.09243 | +0.82% | 0.68x |
| 2 | NEAR/USD | 64.293 | 2.3175 | -1.75% | 0.46x |
| 3 | TAO/USD | 61.560 | 179.8359 | -0.12% | 3.84x |
| 4 | VVV/USD | 54.113 | 35.829 | -0.23% | 2.76x |
| 5 | NIGHT/USD | 52.272 | 0.04125 | -0.55% | 1.40x |
| 6 | UNI/USD | 51.001 | 4.5468 | -0.09% | 3.26x |
| 7 | STRK/USD | 47.710 | 0.05981 | +0.77% | 4.30x |
| 8 | XMR/USD | 45.023 | 398.3 | -0.25% | 0.85x |
| 9 | ZAMA/USD | 40.977 | 0.03127 | +0.74% | 0.09x |
| 10 | PENGU/USD | 38.812 | 0.00329 | -1.05% | 1.26x |
| 11 | RIVER/USD | 30.609 | 1.6507 | -1.40% | 2.72x |
| 12 | FLR/USD | 28.501 | 0.003738 | -0.27% | 0.98x |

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

- Persisted scans: 5876; predictions: 56546; observations: 3548567.
- Matured sampled outcomes across 1/6/24/48h: 172279; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52651343405 · **Generation:** 5876 · **Legacy run:** 52651343405
**Main quote time:** 2026-12-30T01:08:56.112568+00:00 · **Legacy report time:** 2026-12-30T01:09:28.584199+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 179.8359 | 75.94 | -0.12% | 3.84x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.09243 | 72.96 | +0.82% | 0.68x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | VVV/USD | 35.829 | 67.95 | -0.23% | 2.76x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD ⭐ | 0.05981 | 66.58 | +0.77% | 4.30x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | UNI/USD | 4.5468 | 65.56 | -0.09% | 3.26x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.04125 | 53.53 | -0.55% | 1.40x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.3175 | 50.12 | -1.75% | 0.46x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | XMR/USD | 398.3 | 42.24 | -0.25% | 0.85x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 9 | RIVER/USD | 1.6507 | 38.63 | -1.40% | 2.72x | WEAK 44/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PENGU/USD | 0.00329 | 36.17 | -1.05% | 1.26x | WEAK 23/100 | VERY_HIGH 71/100 | Do nothing |
| 11 | ZAMA/USD | 0.03127 | 35.60 | +0.74% | 0.09x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 12 | FLR/USD | 0.003738 | 26.96 | -0.27% | 0.98x | WEAK 13/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05978 | 64.39 | +0.77% | 4.30x | 10200 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD | 0.103799 | 35.20 | +0.15% | 1.83x | 4830 | MODERATE 53/100 | HIGH 60/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
