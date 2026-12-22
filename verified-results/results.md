# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T15:23:42.446005+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51093954467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30135c9dd254ddd77753fdc5390d099bd9ffabdf (atomic ledger/results publication)
**Ledger generation:** 5034 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10186 | 100.747 | 87.359 | +5.67% | -0.32% | 3.62x | 14.7 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.4547 | 72.343 | 50.711 | +2.51% | +1.33% | 3.96x | 6.2 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 29.183 | 66.158 | 47.653 | +0.26% | +0.70% | 2.53x | 7.9 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.082 | 65.354 | 51.689 | +2.17% | -0.27% | 6.85x | 4.9 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRX/USD | 0.278712 | 64.738 | 50.037 | +0.46% | -0.06% | 6.52x | 0.0 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 41.85 | 64.730 | 51.396 | +0.46% | -0.33% | 4.07x | 2.4 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 45318.4 | 64.050 | 59.976 | +0.71% | -0.12% | 1.47x | 0.0 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.15057 | 63.440 | 65.047 | +1.96% | -0.95% | 1.32x | 7.3 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FOLD/USD | 0.02466 | 60.146 | 64.659 | +5.93% | -0.73% | 0.92x | 16.3 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.72908 | 54.663 | 52.862 | +3.49% | +0.40% | 0.98x | 29.8 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XDC/USD | 0.02398 | 41.660 | 35.503 | +1.22% | +0.21% | 1.51x | 8.3 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BNB/USD | 442.19 | 33.243 | 37.026 | +0.27% | -0.18% | 0.71x | 3.4 | 2026-12-22T15:23:35.714420+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 87.359 | 0.10186 | -0.32% | 3.62x |
| 2 | ONDO/USD | 65.047 | 0.15057 | -0.95% | 1.32x |
| 3 | FOLD/USD | 64.659 | 0.02466 | -0.73% | 0.92x |
| 4 | XBT/USD | 59.976 | 45318.4 | -0.12% | 1.47x |
| 5 | DGAI/USD | 52.862 | 0.72908 | +0.40% | 0.98x |
| 6 | CC/USD | 51.689 | 0.082 | -0.27% | 6.85x |
| 7 | LTC/USD | 51.396 | 41.85 | -0.33% | 4.07x |
| 8 | PEARL/USD | 50.711 | 1.4547 | +1.33% | 3.96x |
| 9 | TRX/USD | 50.037 | 0.278712 | -0.06% | 6.52x |
| 10 | VVV/USD | 47.653 | 29.183 | +0.70% | 2.53x |
| 11 | BNB/USD | 37.026 | 442.19 | -0.18% | 0.71x |
| 12 | XDC/USD | 35.503 | 0.02398 | +0.21% | 1.51x |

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

- Persisted scans: 5034; predictions: 49053; observations: 3041030.
- Matured sampled outcomes across 1/6/24/48h: 143476; gap abstentions: 49017. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51093954467 · **Generation:** 5034 · **Legacy run:** 51093954467
**Main quote time:** 2026-12-22T15:23:42.446005+00:00 · **Legacy report time:** 2026-12-22T15:24:29.950527+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10186 | 100.75 | -0.32% | 3.62x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.4547 | 72.34 | +1.33% | 3.96x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | VVV/USD | 29.183 | 66.16 | +0.70% | 2.53x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | CC/USD | 0.082 | 65.35 | -0.27% | 6.85x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | TRX/USD | 0.278712 | 64.74 | -0.06% | 6.52x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 41.85 | 64.73 | -0.33% | 4.07x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 45318.4 | 64.05 | -0.12% | 1.47x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | ONDO/USD | 0.15057 | 63.44 | -0.95% | 1.32x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | FOLD/USD | 0.02466 | 60.15 | -0.73% | 0.92x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 10 | DGAI/USD | 0.72908 | 54.66 | +0.40% | 0.98x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 11 | XDC/USD | 0.02398 | 41.66 | +0.21% | 1.51x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 12 | BNB/USD | 442.19 | 33.24 | -0.18% | 0.71x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4548 | 73.30 | +1.33% | 3.96x | 6743 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
