# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:37:56.617269+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52511889215
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4267a8d9750b5c67b396e990fa54db97e2e7376 (atomic ledger/results publication)
**Ledger generation:** 5796 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09496 | 93.729 | 90.040 | +7.30% | +0.53% | 1.11x | 2.1 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 38.383 | 90.298 | 80.380 | +4.54% | +1.04% | 1.47x | 12.8 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003349 | 87.819 | 64.636 | +5.61% | +1.73% | 2.45x | 14.9 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | AKE/USD | 0.00040274 | 75.104 | 63.859 | +8.32% | +1.07% | 1.59x | 26.6 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.317 | 74.061 | 69.281 | +7.71% | +0.44% | 1.26x | 15.8 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2294 | 73.377 | 60.340 | +1.05% | +0.48% | 2.06x | 4.0 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ZAMA/USD | 0.02973 | 66.161 | 48.623 | +2.73% | +0.51% | 2.96x | 3.4 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ZRX/USD | 0.066 | 64.710 | 58.504 | +8.82% | -0.30% | 1.77x | 37.9 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10868 | 62.773 | 53.762 | +1.94% | +0.42% | 1.69x | 9.2 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZEREBRO/USD | 0.02216 | 58.632 | 59.847 | +6.08% | +0.68% | 0.54x | 27.1 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | KMNO/USD | 0.01835 | 44.604 | 54.279 | +4.44% | -0.11% | 0.09x | 16.4 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.285917 | 32.951 | 41.376 | +0.57% | +0.09% | 0.11x | 1.2 | 2026-12-29T11:37:47.734404+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 90.040 | 0.09496 | +0.53% | 1.11x |
| 2 | VVV/USD | 80.380 | 38.383 | +1.04% | 1.47x |
| 3 | GRASS/USD | 69.281 | 0.317 | +0.44% | 1.26x |
| 4 | PENGU/USD | 64.636 | 0.003349 | +1.73% | 2.45x |
| 5 | AKE/USD | 63.859 | 0.00040274 | +1.07% | 1.59x |
| 6 | NEAR/USD | 60.340 | 2.2294 | +0.48% | 2.06x |
| 7 | ZEREBRO/USD | 59.847 | 0.02216 | +0.68% | 0.54x |
| 8 | ZRX/USD | 58.504 | 0.066 | -0.30% | 1.77x |
| 9 | KMNO/USD | 54.279 | 0.01835 | -0.11% | 0.09x |
| 10 | ALGO/USD | 53.762 | 0.10868 | +0.42% | 1.69x |
| 11 | ZAMA/USD | 48.623 | 0.02973 | +0.51% | 2.96x |
| 12 | TRX/USD | 41.376 | 0.285917 | +0.09% | 0.11x |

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

- Persisted scans: 5796; predictions: 55644; observations: 3500199.
- Matured sampled outcomes across 1/6/24/48h: 169371; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52511889215 · **Generation:** 5796 · **Legacy run:** 52511889215
**Main quote time:** 2026-12-29T11:37:56.617269+00:00 · **Legacy report time:** 2026-12-29T11:38:33.407060+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09496 | 93.73 | +0.53% | 1.11x | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 38.383 | 90.30 | +1.04% | 1.47x | STRONG 95/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003349 | 87.82 | +1.73% | 2.45x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | AKE/USD ⭐ | 0.00040274 | 75.10 | +1.07% | 1.59x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 5 | GRASS/USD ⭐ | 0.317 | 74.06 | +0.44% | 1.26x | STRONG 77/100 | HIGH 66/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2294 | 73.38 | +0.48% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ZAMA/USD ⭐ | 0.02973 | 66.16 | +0.51% | 2.96x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 8 | ZRX/USD | 0.066 | 64.71 | -0.30% | 1.77x | WEAK 37/100 | VERY_HIGH 78/100 | Watch |
| 9 | ALGO/USD ⭐ | 0.10868 | 62.77 | +0.42% | 1.69x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 10 | ZEREBRO/USD | 0.02216 | 58.63 | +0.68% | 0.54x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 11 | KMNO/USD | 0.01835 | 44.60 | -0.11% | 0.09x | WEAK 22/100 | EXTREME 94/100 | Do nothing |
| 12 | TRX/USD | 0.285917 | 32.95 | +0.09% | 0.11x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.289 | 90.00 | +1.04% | 1.47x | 17423 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.09538 | 86.22 | +0.53% | 1.11x | 12631 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.00335 | 79.18 | +1.73% | 2.45x | 2218 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | AKE/USD ⭐ | 0.00040274 | 76.87 | +1.07% | 1.59x | 6365 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 5 | ZAMA/USD ⭐ | 0.02973 | 65.86 | +0.51% | 2.96x | 1771 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 6 | PROS/USD | 0.5846 | 64.74 | +0.10% | 1.03x | 2246 | MODERATE 47/100 | EXTREME 86/100 | Do nothing |
| 7 | NEAR/USD ⭐ | 2.2294 | 62.23 | +0.48% | 2.06x | 12149 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | GRASS/USD ⭐ | 0.317 | 62.03 | +0.44% | 1.26x | 1246 | STRONG 71/100 | HIGH 66/100 | Watch |
| 9 | ALGO/USD ⭐ | 0.10868 | 58.18 | +0.42% | 1.69x | 7355 | STRONG 79/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** CC/USD, VVV/USD, PENGU/USD, AKE/USD, GRASS/USD, NEAR/USD, ZAMA/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
