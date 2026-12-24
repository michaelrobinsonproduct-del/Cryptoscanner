# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T23:11:03.191735+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51683205916
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 412a5cb65ca127446bd12318a39ce157c218bc3e (atomic ledger/results publication)
**Ledger generation:** 5320 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.39 | 86.466 | 71.302 | +3.06% | +0.03% | 2.78x | 4.5 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 49137 | 82.733 | 86.746 | +4.54% | -0.09% | 0.65x | 0.0 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81128 | 81.885 | 87.905 | +4.78% | +0.01% | 0.39x | 1.1 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003114 | 77.893 | 84.731 | +11.53% | +0.35% | 0.14x | 9.6 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | MON/USD | 0.00895 | 75.162 | 74.372 | +7.06% | -0.11% | 1.13x | 11.2 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | SOL/USD | 61.1 | 72.123 | 77.136 | +3.28% | +0.00% | 0.50x | 1.6 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1560.77 | 68.835 | 71.598 | +2.38% | -0.02% | 0.74x | 0.1 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XLM/USD | 0.11924 | 67.332 | 71.785 | +3.50% | -0.05% | 0.58x | 4.9 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1303 | 63.909 | 75.049 | +3.41% | -0.46% | 0.12x | 7.7 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LINK/USD | 7.91334 | 62.507 | 70.550 | +2.63% | -0.10% | 0.25x | 4.3 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.97 | 62.449 | 72.476 | +2.70% | -0.48% | 0.24x | 2.9 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04766 | 61.603 | 66.037 | +4.52% | -0.17% | 0.64x | 2.1 | 2026-12-24T23:10:57.407948+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 87.905 | 0.81128 | +0.01% | 0.39x |
| 2 | XBT/USD | 86.746 | 49137 | -0.09% | 0.65x |
| 3 | PUMP/USD | 84.731 | 0.003114 | +0.35% | 0.14x |
| 4 | SOL/USD | 77.136 | 61.1 | +0.00% | 0.50x |
| 5 | ENA/USD | 75.049 | 0.1303 | -0.46% | 0.12x |
| 6 | MON/USD | 74.372 | 0.00895 | -0.11% | 1.13x |
| 7 | HYPE/USD | 72.476 | 69.97 | -0.48% | 0.24x |
| 8 | XLM/USD | 71.785 | 0.11924 | -0.05% | 0.58x |
| 9 | ETH/USD | 71.598 | 1560.77 | -0.02% | 0.74x |
| 10 | VVV/USD | 71.302 | 33.39 | +0.03% | 2.78x |
| 11 | LINK/USD | 70.550 | 7.91334 | -0.10% | 0.25x |
| 12 | HBAR/USD | 66.037 | 0.04766 | -0.17% | 0.64x |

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

- Persisted scans: 5320; predictions: 51582; observations: 3212772.
- Matured sampled outcomes across 1/6/24/48h: 153124; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51683205916 · **Generation:** 5320 · **Legacy run:** 51683205916
**Main quote time:** 2026-12-24T23:11:03.191735+00:00 · **Legacy report time:** 2026-12-24T23:11:30.871563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.39 | 86.47 | +0.03% | 2.78x | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 49137 | 82.73 | -0.09% | 0.65x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 3 | XRP/USD | 0.81128 | 81.88 | +0.01% | 0.39x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD | 0.003114 | 77.89 | +0.35% | 0.14x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | MON/USD | 0.00895 | 75.16 | -0.11% | 1.13x | WEAK 43/100 | VERY_HIGH 79/100 | Watch |
| 6 | SOL/USD | 61.1 | 72.12 | +0.00% | 0.50x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1560.77 | 68.84 | -0.02% | 0.74x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | XLM/USD | 0.11924 | 67.33 | -0.05% | 0.58x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | ENA/USD | 0.1303 | 63.91 | -0.46% | 0.12x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | LINK/USD | 7.91334 | 62.51 | -0.10% | 0.25x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | HYPE/USD | 69.97 | 62.45 | -0.48% | 0.24x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | HBAR/USD | 0.04766 | 61.60 | -0.17% | 0.64x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
