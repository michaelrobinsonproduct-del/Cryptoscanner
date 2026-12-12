# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T18:30:31.274963+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49009733751
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b7aa513fd08d6384b8e7b5ab80e38541d2ef8463 (atomic ledger/results publication)
**Ledger generation:** 3927 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FLR/USD | 0.00424 | 79.290 | 66.401 | +5.66% | -0.42% | 2.51x | 9.4 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XBT/USD | 47627.8 | 78.340 | 65.357 | +1.48% | -0.24% | 2.42x | 0.0 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 39.92 | 75.486 | 75.309 | +3.26% | +0.35% | 0.84x | 5.0 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.82771 | 68.078 | 72.716 | +7.77% | -0.57% | 0.82x | 33.9 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | VVV/USD | 22.301 | 62.724 | 46.151 | +1.98% | +0.31% | 3.31x | 9.9 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1457.19 | 60.869 | 59.019 | +0.58% | -0.22% | 1.30x | 0.1 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 723.44 | 59.940 | 59.687 | +0.91% | -0.43% | 1.24x | 3.3 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77819 | 58.807 | 58.451 | +0.53% | -0.41% | 1.24x | 0.5 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5797 | 57.280 | 44.855 | +0.43% | -0.19% | 2.34x | 1.7 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.724 | 57.009 | 42.533 | +0.77% | -0.10% | 4.18x | 5.2 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | JUP/USD | 0.19884 | 53.313 | 38.714 | +1.81% | -0.08% | 4.21x | 12.6 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04687 | 51.757 | 38.351 | +0.51% | -0.32% | 4.41x | 2.1 | 2026-12-12T18:30:22.361215+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 75.309 | 39.92 | +0.35% | 0.84x |
| 2 | DGAI/USD | 72.716 | 0.82771 | -0.57% | 0.82x |
| 3 | FLR/USD | 66.401 | 0.00424 | -0.42% | 2.51x |
| 4 | XBT/USD | 65.357 | 47627.8 | -0.24% | 2.42x |
| 5 | ZEC/USD | 59.687 | 723.44 | -0.43% | 1.24x |
| 6 | ETH/USD | 59.019 | 1457.19 | -0.22% | 1.30x |
| 7 | XRP/USD | 58.451 | 0.77819 | -0.41% | 1.24x |
| 8 | VVV/USD | 46.151 | 22.301 | +0.31% | 3.31x |
| 9 | SUI/USD | 44.855 | 0.5797 | -0.19% | 2.34x |
| 10 | AVAX/USD | 42.533 | 5.724 | -0.10% | 4.18x |
| 11 | JUP/USD | 38.714 | 0.19884 | -0.08% | 4.21x |
| 12 | HBAR/USD | 38.351 | 0.04687 | -0.32% | 4.41x |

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

- Persisted scans: 3927; predictions: 37361; observations: 2376412.
- Matured sampled outcomes across 1/6/24/48h: 108521; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 852 (sampled only; not a success-rate estimate).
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

**Writer:** 49009733751 · **Generation:** 3927 · **Legacy run:** 49009733751
**Main quote time:** 2026-12-12T18:30:31.274963+00:00 · **Legacy report time:** 2026-12-12T18:31:17.864611+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD | 0.00424 | 79.29 | -0.42% | 2.51x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 2 | XBT/USD | 47627.8 | 78.34 | -0.24% | 2.42x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 39.92 | 75.49 | +0.35% | 0.84x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD | 0.82771 | 68.08 | -0.57% | 0.82x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | VVV/USD ⭐ | 22.301 | 62.72 | +0.31% | 3.31x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD | 1457.19 | 60.87 | -0.22% | 1.30x | WEAK 40/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 723.44 | 59.94 | -0.43% | 1.24x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.77819 | 58.81 | -0.41% | 1.24x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | SUI/USD | 0.5797 | 57.28 | -0.19% | 2.34x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 5.724 | 57.01 | -0.10% | 4.18x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | JUP/USD | 0.19884 | 53.31 | -0.08% | 4.21x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 12 | HBAR/USD | 0.04687 | 51.76 | -0.32% | 4.41x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.326 | 60.46 | +0.31% | 3.31x | 3741 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
