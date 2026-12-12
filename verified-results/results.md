# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T10:20:57.467372+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48962041090
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bb50631560e7055c70cb2af544931e154fdf10e7 (atomic ledger/results publication)
**Ledger generation:** 3890 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 745.16 | 80.709 | 80.002 | +3.94% | -0.02% | 1.08x | 5.1 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.08812 | 79.595 | 68.637 | +7.67% | +2.32% | 0.94x | 25.0 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | LTC/USD | 38.83 | 73.430 | 56.791 | +0.44% | +1.04% | 2.14x | 2.6 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | AVAX/USD | 5.827 | 72.845 | 57.845 | +2.59% | +0.00% | 3.08x | 1.7 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1319 | 67.937 | 72.570 | +10.38% | -1.05% | 1.06x | 7.6 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 6 | XBT/USD | 47690.2 | 61.925 | 66.288 | +1.61% | +0.05% | 0.54x | 0.0 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 57.94 | 60.497 | 61.216 | +1.13% | +0.14% | 0.86x | 3.5 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0993 | 58.979 | 61.848 | +3.12% | +0.20% | 0.61x | 10.1 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 59.98 | 58.897 | 56.156 | +0.28% | -0.27% | 1.41x | 1.7 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77957 | 58.832 | 59.507 | +0.71% | -0.01% | 0.94x | 0.9 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.270322 | 56.170 | 47.036 | +1.00% | +0.03% | 1.90x | 1.5 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1462.26 | 54.794 | 61.469 | +0.93% | -0.11% | 0.39x | 0.1 | 2026-12-12T10:20:48.885484+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.002 | 745.16 | -0.02% | 1.08x |
| 2 | PONS/USD | 72.570 | 0.1319 | -1.05% | 1.06x |
| 3 | TRUST/USD | 68.637 | 0.08812 | +2.32% | 0.94x |
| 4 | XBT/USD | 66.288 | 47690.2 | +0.05% | 0.54x |
| 5 | ENA/USD | 61.848 | 0.0993 | +0.20% | 0.61x |
| 6 | ETH/USD | 61.469 | 1462.26 | -0.11% | 0.39x |
| 7 | SOL/USD | 61.216 | 57.94 | +0.14% | 0.86x |
| 8 | XRP/USD | 59.507 | 0.77957 | -0.01% | 0.94x |
| 9 | AVAX/USD | 57.845 | 5.827 | +0.00% | 3.08x |
| 10 | LTC/USD | 56.791 | 38.83 | +1.04% | 2.14x |
| 11 | HYPE/USD | 56.156 | 59.98 | -0.27% | 1.41x |
| 12 | TRX/USD | 47.036 | 0.270322 | +0.03% | 1.90x |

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

- Persisted scans: 3890; predictions: 36917; observations: 2354175.
- Matured sampled outcomes across 1/6/24/48h: 106820; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 805 (sampled only; not a success-rate estimate).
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

**Writer:** 48962041090 · **Generation:** 3890 · **Legacy run:** 48962041090
**Main quote time:** 2026-12-12T10:20:57.467372+00:00 · **Legacy report time:** 2026-12-12T10:21:51.515076+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 745.16 | 80.71 | -0.02% | 1.08x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | TRUST/USD | 0.08812 | 79.60 | +2.32% | 0.94x | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 3 | LTC/USD | 38.83 | 73.43 | +1.04% | 2.14x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | AVAX/USD | 5.827 | 72.85 | +0.00% | 3.08x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | PONS/USD | 0.1319 | 67.94 | -1.05% | 1.06x | WEAK 44/100 | VERY_HIGH 84/100 | Watch |
| 6 | XBT/USD | 47690.2 | 61.92 | +0.05% | 0.54x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 57.94 | 60.50 | +0.14% | 0.86x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 8 | ENA/USD | 0.0993 | 58.98 | +0.20% | 0.61x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD | 59.98 | 58.90 | -0.27% | 1.41x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.77957 | 58.83 | -0.01% | 0.94x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | TRX/USD | 0.270322 | 56.17 | +0.03% | 1.90x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1462.26 | 54.79 | -0.11% | 0.39x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.78807 | 63.25 | +0.06% | 1.30x | 37088 | MODERATE 52/100 | HIGH 61/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
