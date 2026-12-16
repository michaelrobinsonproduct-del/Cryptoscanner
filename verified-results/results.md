# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T05:54:09.097374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49729588611
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bb6015eff8cd346220948def3f8ce2c08dcbe5fa (atomic ledger/results publication)
**Ledger generation:** 4344 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1512 | 86.856 | 69.860 | +10.12% | +0.40% | 2.86x | 13.3 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XMR/USD | 359.75 | 80.273 | 73.975 | +2.99% | +0.55% | 1.36x | 3.9 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 151.7122 | 78.778 | 86.043 | +5.06% | +0.07% | 0.24x | 8.7 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 42.51 | 75.572 | 85.398 | +4.68% | -0.56% | 0.30x | 4.7 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VVV/USD | 24.012 | 75.302 | 74.234 | +4.32% | -0.26% | 1.24x | 9.6 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.824 | 68.887 | 70.744 | +8.71% | +0.10% | 0.77x | 14.6 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SOL/USD | 55.79 | 62.658 | 66.490 | +1.77% | -0.27% | 0.75x | 1.8 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1405.17 | 61.912 | 68.166 | +1.89% | -0.10% | 0.42x | 0.1 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 44748.6 | 56.822 | 63.057 | +1.15% | -0.22% | 0.48x | 0.0 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0445223 | 56.245 | 49.937 | +1.00% | -0.41% | 1.84x | 0.2 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 63.17 | 54.825 | 65.491 | +1.84% | -0.38% | 0.12x | 4.7 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 433.54 | 54.682 | 57.306 | +0.80% | -0.15% | 0.81x | 1.6 | 2026-12-16T05:54:01.073950+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 86.043 | 151.7122 | +0.07% | 0.24x |
| 2 | LTC/USD | 85.398 | 42.51 | -0.56% | 0.30x |
| 3 | VVV/USD | 74.234 | 24.012 | -0.26% | 1.24x |
| 4 | XMR/USD | 73.975 | 359.75 | +0.55% | 1.36x |
| 5 | TRUMP/USD | 70.744 | 0.824 | +0.10% | 0.77x |
| 6 | PONS/USD | 69.860 | 0.1512 | +0.40% | 2.86x |
| 7 | ETH/USD | 68.166 | 1405.17 | -0.10% | 0.42x |
| 8 | SOL/USD | 66.490 | 55.79 | -0.27% | 0.75x |
| 9 | HYPE/USD | 65.491 | 63.17 | -0.38% | 0.12x |
| 10 | XBT/USD | 63.057 | 44748.6 | -0.22% | 0.48x |
| 11 | BNB/USD | 57.306 | 433.54 | -0.15% | 0.81x |
| 12 | XDG/USD | 49.937 | 0.0445223 | -0.41% | 1.84x |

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

- Persisted scans: 4344; predictions: 42022; observations: 2626468.
- Matured sampled outcomes across 1/6/24/48h: 123743; gap abstentions: 39229. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49729588611 · **Generation:** 4344 · **Legacy run:** 49729588611
**Main quote time:** 2026-12-16T05:54:09.097374+00:00 · **Legacy report time:** 2026-12-16T05:54:38.103860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1512 | 86.86 | +0.40% | 2.86x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | XMR/USD ⭐ | 359.75 | 80.27 | +0.55% | 1.36x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 151.7122 | 78.78 | +0.07% | 0.24x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 42.51 | 75.57 | -0.56% | 0.30x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 5 | VVV/USD | 24.012 | 75.30 | -0.26% | 1.24x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 6 | TRUMP/USD | 0.824 | 68.89 | +0.10% | 0.77x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 7 | SOL/USD | 55.79 | 62.66 | -0.27% | 0.75x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1405.17 | 61.91 | -0.10% | 0.42x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 44748.6 | 56.82 | -0.22% | 0.48x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XDG/USD | 0.0445223 | 56.24 | -0.41% | 1.84x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 63.17 | 54.82 | -0.38% | 0.12x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 433.54 | 54.68 | -0.15% | 0.81x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1509 | 81.27 | +0.40% | 2.86x | 5156 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 360.04 | 76.93 | +0.55% | 1.36x | 10299 | STRONG 88/100 | HIGH 61/100 | Watch |

**Same-run overlap:** PONS/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
