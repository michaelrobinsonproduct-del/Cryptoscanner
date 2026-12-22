# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T12:33:29.315157+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51057694583
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9122d75c89eb2a5379a1508027b7dcadc6be2e81 (atomic ledger/results publication)
**Ledger generation:** 5017 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 581; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10209 | 82.353 | 91.009 | +5.91% | -0.17% | 0.22x | 10.8 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15254 | 76.033 | 70.493 | +3.29% | +0.23% | 1.44x | 15.1 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.74209 | 71.594 | 74.799 | +5.34% | -0.05% | 0.70x | 12.8 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | VVV/USD | 29.317 | 67.544 | 52.151 | +0.72% | +0.08% | 5.25x | 5.5 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 45469.5 | 66.828 | 61.898 | +1.05% | +0.18% | 1.40x | 0.9 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.72 | 63.190 | 59.385 | +0.84% | -0.20% | 1.48x | 3.0 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.08301 | 61.642 | 61.691 | +3.43% | -0.18% | 1.08x | 1.2 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | WLD/USD | 0.248 | 57.412 | 61.615 | +3.72% | +0.32% | 0.42x | 8.1 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 41.97 | 54.207 | 52.654 | +0.74% | -0.17% | 1.24x | 4.8 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEC/USD | 615.72 | 53.883 | 61.145 | +1.06% | +0.05% | 0.25x | 2.6 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.278808 | 46.765 | 49.968 | +0.49% | +0.03% | 0.67x | 1.0 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 443.46 | 43.327 | 39.941 | +0.56% | +0.12% | 1.28x | 2.7 | 2026-12-22T12:33:20.497962+00:00 | Not calibrated | MODERATE 47/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.009 | 0.10209 | -0.17% | 0.22x |
| 2 | DGAI/USD | 74.799 | 0.74209 | -0.05% | 0.70x |
| 3 | ONDO/USD | 70.493 | 0.15254 | +0.23% | 1.44x |
| 4 | XBT/USD | 61.898 | 45469.5 | +0.18% | 1.40x |
| 5 | CC/USD | 61.691 | 0.08301 | -0.18% | 1.08x |
| 6 | WLD/USD | 61.615 | 0.248 | +0.32% | 0.42x |
| 7 | ZEC/USD | 61.145 | 615.72 | +0.05% | 0.25x |
| 8 | HYPE/USD | 59.385 | 65.72 | -0.20% | 1.48x |
| 9 | LTC/USD | 52.654 | 41.97 | -0.17% | 1.24x |
| 10 | VVV/USD | 52.151 | 29.317 | +0.08% | 5.25x |
| 11 | TRX/USD | 49.968 | 0.278808 | +0.03% | 0.67x |
| 12 | BNB/USD | 39.941 | 443.46 | +0.12% | 1.28x |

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

- Persisted scans: 5017; predictions: 48859; observations: 3031047.
- Matured sampled outcomes across 1/6/24/48h: 143035; gap abstentions: 48883. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51057694583 · **Generation:** 5017 · **Legacy run:** 51057694583
**Main quote time:** 2026-12-22T12:33:29.315157+00:00 · **Legacy report time:** 2026-12-22T12:34:18.494039+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10209 | 82.35 | -0.17% | 0.22x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15254 | 76.03 | +0.23% | 1.44x | STRONG 88/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.74209 | 71.59 | -0.05% | 0.70x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 4 | VVV/USD | 29.317 | 67.54 | +0.08% | 5.25x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 45469.5 | 66.83 | +0.18% | 1.40x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 65.72 | 63.19 | -0.20% | 1.48x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.08301 | 61.64 | -0.18% | 1.08x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | WLD/USD | 0.248 | 57.41 | +0.32% | 0.42x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 41.97 | 54.21 | -0.17% | 1.24x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | ZEC/USD | 615.72 | 53.88 | +0.05% | 0.25x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.278808 | 46.76 | +0.03% | 0.67x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 443.46 | 43.33 | +0.12% | 1.28x | MODERATE 47/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15254 | 78.94 | +0.23% | 1.44x | 30367 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 45468.8 | 66.67 | +0.18% | 1.40x | 158581 | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | GBP/USD | 1.27991 | 61.59 | +0.05% | 2.90x | 27559 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ONDO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
