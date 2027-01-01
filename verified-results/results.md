# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T12:33:17.273999+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53138043544
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b85412bbf9419bd053f2d31c06a320b9e9e2fe0e (atomic ledger/results publication)
**Ledger generation:** 6150 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.7159 | 95.918 | 96.685 | +8.75% | +0.38% | 0.74x | 6.6 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 71.98 | 88.477 | 74.311 | +2.86% | -0.17% | 4.26x | 1.4 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ADA/USD | 0.128878 | 82.554 | 77.144 | +3.44% | -0.30% | 1.69x | 3.8 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.53395 | 75.035 | 65.787 | +1.80% | -0.15% | 2.00x | 3.6 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2661 | 74.975 | 73.410 | +9.73% | +1.10% | 0.61x | 7.5 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04301 | 72.280 | 75.387 | +6.01% | +0.26% | 0.56x | 7.0 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006561 | 72.153 | 68.050 | +9.70% | -1.21% | 2.01x | 16.8 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.129 | 71.379 | 79.724 | +5.56% | -0.54% | 0.44x | 7.8 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | TAO/USD | 153.1168 | 69.580 | 55.129 | +0.40% | -0.11% | 3.79x | 5.4 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | STRK/USD | 0.08128 | 66.339 | 83.321 | +5.37% | -2.09% | 0.35x | 18.5 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5586 | 60.625 | 66.216 | +1.73% | -0.18% | 0.53x | 1.8 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ZEC/USD | 1025.7 | 57.139 | 65.045 | +1.44% | -0.17% | 0.29x | 0.1 | 2027-01-01T12:33:09.708723+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.685 | 2.7159 | +0.38% | 0.74x |
| 2 | STRK/USD | 83.321 | 0.08128 | -2.09% | 0.35x |
| 3 | ENA/USD | 79.724 | 0.129 | -0.54% | 0.44x |
| 4 | ADA/USD | 77.144 | 0.128878 | -0.30% | 1.69x |
| 5 | NIGHT/USD | 75.387 | 0.04301 | +0.26% | 0.56x |
| 6 | HYPE/USD | 74.311 | 71.98 | -0.17% | 4.26x |
| 7 | TIA/USD | 73.410 | 0.2661 | +1.10% | 0.61x |
| 8 | DRIFT/USD | 68.050 | 0.006561 | -1.21% | 2.01x |
| 9 | SUI/USD | 66.216 | 0.5586 | -0.18% | 0.53x |
| 10 | LINK/USD | 65.787 | 7.53395 | -0.15% | 2.00x |
| 11 | ZEC/USD | 65.045 | 1025.7 | -0.17% | 0.29x |
| 12 | TAO/USD | 55.129 | 153.1168 | -0.11% | 3.79x |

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

- Persisted scans: 6150; predictions: 59691; observations: 3714341.
- Matured sampled outcomes across 1/6/24/48h: 185423; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53138043544 · **Generation:** 6150 · **Legacy run:** 53138043544
**Main quote time:** 2027-01-01T12:33:17.273999+00:00 · **Legacy report time:** 2027-01-01T12:34:07.871905+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.7159 | 95.92 | +0.38% | 0.74x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD | 71.98 | 88.48 | -0.17% | 4.26x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | ADA/USD | 0.128878 | 82.55 | -0.30% | 1.69x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.53395 | 75.04 | -0.15% | 2.00x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | TIA/USD | 0.2661 | 74.97 | +1.10% | 0.61x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 6 | NIGHT/USD | 0.04301 | 72.28 | +0.26% | 0.56x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 7 | DRIFT/USD | 0.006561 | 72.15 | -1.21% | 2.01x | MODERATE 61/100 | VERY_HIGH 83/100 | Do nothing |
| 8 | ENA/USD | 0.129 | 71.38 | -0.54% | 0.44x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | TAO/USD | 153.1168 | 69.58 | -0.11% | 3.79x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | STRK/USD | 0.08128 | 66.34 | -2.09% | 0.35x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 11 | SUI/USD | 0.5586 | 60.63 | -0.18% | 0.53x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | ZEC/USD | 1025.7 | 57.14 | -0.17% | 0.29x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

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
