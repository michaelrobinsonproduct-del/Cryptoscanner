# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T18:40:40.120838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49010782767
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aa2241971002185f4d22ae64873d22135005b679 (atomic ledger/results publication)
**Ledger generation:** 3928 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.1 | 84.605 | 78.579 | +3.72% | +0.07% | 1.57x | 5.0 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 47658.1 | 75.293 | 65.809 | +1.55% | -0.04% | 1.97x | 0.0 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.77923 | 74.667 | 59.584 | +0.66% | +0.02% | 2.57x | 0.1 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1457.91 | 74.343 | 59.367 | +0.63% | -0.00% | 2.86x | 0.1 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 722.53 | 73.320 | 58.590 | +0.78% | -0.05% | 8.91x | 3.7 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.83298 | 69.392 | 67.396 | +8.46% | +0.85% | 0.77x | 44.7 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 7 | FLR/USD | 0.004244 | 63.479 | 64.754 | +5.76% | -0.07% | 0.91x | 14.1 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | MON/USD | 0.00674 | 60.409 | 44.984 | +3.69% | +3.06% | 1.01x | 29.7 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 89/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.272241 | 60.044 | 48.215 | +1.71% | +0.07% | 2.15x | 1.6 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | VVV/USD | 22.304 | 59.471 | 47.135 | +2.00% | +0.13% | 2.17x | 8.1 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.047595 | 56.556 | 40.806 | +0.67% | +0.15% | 3.91x | 3.1 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BNB/USD | 448.41 | 52.140 | 37.508 | +0.65% | -0.07% | 2.65x | 3.8 | 2026-12-12T18:40:32.438358+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 78.579 | 40.1 | +0.07% | 1.57x |
| 2 | DGAI/USD | 67.396 | 0.83298 | +0.85% | 0.77x |
| 3 | XBT/USD | 65.809 | 47658.1 | -0.04% | 1.97x |
| 4 | FLR/USD | 64.754 | 0.004244 | -0.07% | 0.91x |
| 5 | XRP/USD | 59.584 | 0.77923 | +0.02% | 2.57x |
| 6 | ETH/USD | 59.367 | 1457.91 | -0.00% | 2.86x |
| 7 | ZEC/USD | 58.590 | 722.53 | -0.05% | 8.91x |
| 8 | TRX/USD | 48.215 | 0.272241 | +0.07% | 2.15x |
| 9 | VVV/USD | 47.135 | 22.304 | +0.13% | 2.17x |
| 10 | MON/USD | 44.984 | 0.00674 | +3.06% | 1.01x |
| 11 | XDG/USD | 40.806 | 0.047595 | +0.15% | 3.91x |
| 12 | BNB/USD | 37.508 | 448.41 | -0.07% | 2.65x |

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

- Persisted scans: 3928; predictions: 37373; observations: 2377013.
- Matured sampled outcomes across 1/6/24/48h: 108557; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 854 (sampled only; not a success-rate estimate).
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

**Writer:** 49010782767 · **Generation:** 3928 · **Legacy run:** 49010782767
**Main quote time:** 2026-12-12T18:40:40.120838+00:00 · **Legacy report time:** 2026-12-12T18:41:22.449117+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.1 | 84.61 | +0.07% | 1.57x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 47658.1 | 75.29 | -0.04% | 1.97x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.77923 | 74.67 | +0.02% | 2.57x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1457.91 | 74.34 | -0.00% | 2.86x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 722.53 | 73.32 | -0.05% | 8.91x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | DGAI/USD | 0.83298 | 69.39 | +0.85% | 0.77x | MODERATE 50/100 | VERY_HIGH 84/100 | Watch |
| 7 | FLR/USD | 0.004244 | 63.48 | -0.07% | 0.91x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 8 | MON/USD ⭐ | 0.00674 | 60.41 | +3.06% | 1.01x | MODERATE 65/100 | EXTREME 89/100 | Do nothing |
| 9 | TRX/USD ⭐ | 0.272241 | 60.04 | +0.07% | 2.15x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | VVV/USD ⭐ | 22.304 | 59.47 | +0.13% | 2.17x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD ⭐ | 0.047595 | 56.56 | +0.15% | 3.91x | STRONG 83/100 | HIGH 55/100 | Watch |
| 12 | BNB/USD | 448.41 | 52.14 | -0.07% | 2.65x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.14 | 95.44 | +0.07% | 1.57x | 18819 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | MON/USD ⭐ | 0.00678 | 76.34 | +3.06% | 1.01x | 2137 | STRONG 78/100 | VERY_HIGH 83/100 | Watch |
| 3 | TRX/USD ⭐ | 0.272241 | 63.27 | +0.07% | 2.15x | 3150 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 57.43 | 59.82 | +0.12% | 3.52x | 28353 | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 22.304 | 59.60 | +0.13% | 2.17x | 3724 | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.047595 | 58.01 | +0.15% | 3.91x | 3474 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, MON/USD, TRX/USD, VVV/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
