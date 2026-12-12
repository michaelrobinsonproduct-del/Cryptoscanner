# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T14:40:55.013073+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48986210984
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d69cd0de53c73ac489f9c0c58d2ca343b7abf47e (atomic ledger/results publication)
**Ledger generation:** 3909 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.63 | 87.068 | 70.041 | +2.51% | +0.41% | 4.07x | 5.0 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.81699 | 79.694 | 74.620 | +6.38% | +1.08% | 0.97x | 28.8 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ZEC/USD | 739.42 | 75.903 | 75.529 | +3.14% | -0.27% | 1.17x | 2.8 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78589 | 73.335 | 65.225 | +1.52% | -0.04% | 1.83x | 0.9 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48090.4 | 71.172 | 72.257 | +2.47% | -0.08% | 0.93x | 0.0 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 58.17 | 69.721 | 64.893 | +1.54% | -0.12% | 1.54x | 1.7 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TAO/USD | 148.3664 | 68.928 | 54.231 | +1.12% | -0.06% | 3.32x | 3.4 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | FLR/USD | 0.004321 | 66.265 | 69.431 | +7.68% | -0.16% | 0.76x | 13.9 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0480273 | 63.232 | 47.925 | +1.58% | +0.06% | 13.22x | 1.2 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5864 | 62.094 | 55.885 | +1.59% | -0.02% | 1.63x | 3.4 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1472.34 | 61.931 | 66.204 | +1.62% | -0.11% | 0.63x | 0.3 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | BNB/USD | 452.49 | 61.676 | 46.013 | +1.56% | +0.13% | 3.59x | 3.5 | 2026-12-12T14:40:48.912186+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.529 | 739.42 | -0.27% | 1.17x |
| 2 | DGAI/USD | 74.620 | 0.81699 | +1.08% | 0.97x |
| 3 | XBT/USD | 72.257 | 48090.4 | -0.08% | 0.93x |
| 4 | LTC/USD | 70.041 | 39.63 | +0.41% | 4.07x |
| 5 | FLR/USD | 69.431 | 0.004321 | -0.16% | 0.76x |
| 6 | ETH/USD | 66.204 | 1472.34 | -0.11% | 0.63x |
| 7 | XRP/USD | 65.225 | 0.78589 | -0.04% | 1.83x |
| 8 | SOL/USD | 64.893 | 58.17 | -0.12% | 1.54x |
| 9 | SUI/USD | 55.885 | 0.5864 | -0.02% | 1.63x |
| 10 | TAO/USD | 54.231 | 148.3664 | -0.06% | 3.32x |
| 11 | XDG/USD | 47.925 | 0.0480273 | +0.06% | 13.22x |
| 12 | BNB/USD | 46.013 | 452.49 | +0.13% | 3.59x |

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

- Persisted scans: 3909; predictions: 37145; observations: 2365594.
- Matured sampled outcomes across 1/6/24/48h: 107694; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 833 (sampled only; not a success-rate estimate).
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

**Writer:** 48986210984 · **Generation:** 3909 · **Legacy run:** 48986210984
**Main quote time:** 2026-12-12T14:40:55.013073+00:00 · **Legacy report time:** 2026-12-12T14:41:38.508020+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.63 | 87.07 | +0.41% | 4.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.81699 | 79.69 | +1.08% | 0.97x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 3 | ZEC/USD | 739.42 | 75.90 | -0.27% | 1.17x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | XRP/USD | 0.78589 | 73.34 | -0.04% | 1.83x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48090.4 | 71.17 | -0.08% | 0.93x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 58.17 | 69.72 | -0.12% | 1.54x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | TAO/USD | 148.3664 | 68.93 | -0.06% | 3.32x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | FLR/USD | 0.004321 | 66.27 | -0.16% | 0.76x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 9 | XDG/USD ⭐ | 0.0480273 | 63.23 | +0.06% | 13.22x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.5864 | 62.09 | -0.02% | 1.63x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD | 1472.34 | 61.93 | -0.11% | 0.63x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | BNB/USD | 452.49 | 61.68 | +0.13% | 3.59x | STRONG 76/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.67 | 87.53 | +0.41% | 4.07x | 21358 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD | 0.1346 | 75.20 | +0.97% | 1.39x | 4503 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | XDG/USD ⭐ | 0.048048 | 68.48 | +0.06% | 13.22x | 3845 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | LCX/USD | 0.02749 | 67.69 | +0.70% | 1.53x | 8025 | STRONG 79/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LTC/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
