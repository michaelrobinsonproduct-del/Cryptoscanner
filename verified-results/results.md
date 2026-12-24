# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T17:32:43.768946+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51633952959
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 18654f3d7ea3026f63ce6d2b308782f1332b438f (atomic ledger/results publication)
**Ledger generation:** 5295 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 777.58 | 103.622 | 96.526 | +9.25% | +0.86% | 1.28x | 6.9 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 49642.8 | 93.906 | 94.228 | +5.61% | -0.10% | 1.02x | 0.1 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | LINK/USD | 7.98645 | 86.713 | 72.365 | +3.58% | +0.23% | 2.32x | 5.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.80863 | 81.891 | 85.446 | +4.44% | -0.28% | 0.78x | 1.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003068 | 77.882 | 87.811 | +9.89% | -0.49% | 0.25x | 9.8 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1577.46 | 77.372 | 78.692 | +3.47% | -0.01% | 0.87x | 1.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.119183 | 76.944 | 69.142 | +3.45% | +0.03% | 1.77x | 2.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 61.2 | 76.101 | 78.321 | +3.45% | -0.10% | 0.83x | 1.6 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | VVV/USD | 33.516 | 74.493 | 75.228 | +3.44% | -0.59% | 1.22x | 7.8 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1315 | 72.553 | 77.945 | +4.37% | +0.46% | 0.23x | 15.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.452 | 70.623 | 75.218 | +6.29% | -0.24% | 0.66x | 8.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04794 | 69.863 | 70.172 | +5.13% | +0.00% | 0.97x | 4.2 | 2026-12-24T17:32:35.457161+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.526 | 777.58 | +0.86% | 1.28x |
| 2 | XBT/USD | 94.228 | 49642.8 | -0.10% | 1.02x |
| 3 | PUMP/USD | 87.811 | 0.003068 | -0.49% | 0.25x |
| 4 | XRP/USD | 85.446 | 0.80863 | -0.28% | 0.78x |
| 5 | ETH/USD | 78.692 | 1577.46 | -0.01% | 0.87x |
| 6 | SOL/USD | 78.321 | 61.2 | -0.10% | 0.83x |
| 7 | ENA/USD | 77.945 | 0.1315 | +0.46% | 0.23x |
| 8 | VVV/USD | 75.228 | 33.516 | -0.59% | 1.22x |
| 9 | LIGHTER/USD | 75.218 | 2.452 | -0.24% | 0.66x |
| 10 | LINK/USD | 72.365 | 7.98645 | +0.23% | 2.32x |
| 11 | HBAR/USD | 70.172 | 0.04794 | +0.00% | 0.97x |
| 12 | XLM/USD | 69.142 | 0.119183 | +0.03% | 1.77x |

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

- Persisted scans: 5295; predictions: 51282; observations: 3197697.
- Matured sampled outcomes across 1/6/24/48h: 151832; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1119 (sampled only; not a success-rate estimate).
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

**Writer:** 51633952959 · **Generation:** 5295 · **Legacy run:** 51633952959
**Main quote time:** 2026-12-24T17:32:43.768946+00:00 · **Legacy report time:** 2026-12-24T17:33:06.229187+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 777.58 | 103.62 | +0.86% | 1.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 49642.8 | 93.91 | -0.10% | 1.02x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | LINK/USD ⭐ | 7.98645 | 86.71 | +0.23% | 2.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.80863 | 81.89 | -0.28% | 0.78x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | PUMP/USD | 0.003068 | 77.88 | -0.49% | 0.25x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1577.46 | 77.37 | -0.01% | 0.87x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD | 0.119183 | 76.94 | +0.03% | 1.77x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 61.2 | 76.10 | -0.10% | 0.83x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | VVV/USD | 33.516 | 74.49 | -0.59% | 1.22x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 10 | ENA/USD | 0.1315 | 72.55 | +0.46% | 0.23x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 11 | LIGHTER/USD | 2.452 | 70.62 | -0.24% | 0.66x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 12 | HBAR/USD | 0.04794 | 69.86 | +0.00% | 0.97x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 777.5 | 100.00 | +0.86% | 1.28x | 43860 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.99096 | 89.17 | +0.23% | 2.32x | 5798 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
