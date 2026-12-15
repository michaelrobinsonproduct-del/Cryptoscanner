# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T17:29:59.288244+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49601931433
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76b0993bbb1cf21aee7f99bd63c319a0c3e708ea (atomic ledger/results publication)
**Ledger generation:** 4273 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0989 | 117.103 | 96.458 | +8.68% | +1.13% | 3.02x | 7.1 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEARL/USD | 1.619 | 90.350 | 77.425 | +11.32% | +1.12% | 1.73x | 8.0 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.04394 | 66.261 | 60.440 | +3.80% | +2.32% | 0.42x | 25.0 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | VVV/USD | 22.273 | 59.610 | 67.710 | +3.50% | -0.10% | 0.24x | 9.9 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.07245 | 57.355 | 63.213 | +3.57% | -0.80% | 0.81x | 1.4 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | LINK/USD | 6.94464 | 56.591 | 59.546 | +0.80% | -0.01% | 0.71x | 2.0 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ADA/USD | 0.12038 | 55.668 | 58.852 | +2.28% | -0.17% | 0.76x | 7.4 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | QNT/USD | 113.38 | 55.525 | 58.630 | +1.97% | -0.53% | 0.95x | 5.3 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 61.51 | 55.299 | 60.966 | +0.97% | -0.19% | 0.53x | 1.6 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TIA/USD | 0.2293 | 54.281 | 38.626 | +1.64% | +0.13% | 4.66x | 8.7 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 11 | CRV/USD | 0.12005 | 45.885 | 50.644 | +2.97% | +0.58% | 0.24x | 9.2 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8211 | 44.599 | 45.509 | +0.75% | +0.15% | 0.84x | 3.9 | 2026-12-15T17:29:50.553639+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.458 | 0.0989 | +1.13% | 3.02x |
| 2 | PEARL/USD | 77.425 | 1.619 | +1.12% | 1.73x |
| 3 | VVV/USD | 67.710 | 22.273 | -0.10% | 0.24x |
| 4 | CC/USD | 63.213 | 0.07245 | -0.80% | 0.81x |
| 5 | HYPE/USD | 60.966 | 61.51 | -0.19% | 0.53x |
| 6 | STRK/USD | 60.440 | 0.04394 | +2.32% | 0.42x |
| 7 | LINK/USD | 59.546 | 6.94464 | -0.01% | 0.71x |
| 8 | ADA/USD | 58.852 | 0.12038 | -0.17% | 0.76x |
| 9 | QNT/USD | 58.630 | 113.38 | -0.53% | 0.95x |
| 10 | CRV/USD | 50.644 | 0.12005 | +0.58% | 0.24x |
| 11 | UNI/USD | 45.509 | 3.8211 | +0.15% | 0.84x |
| 12 | TIA/USD | 38.626 | 0.2293 | +0.13% | 4.66x |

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

- Persisted scans: 4273; predictions: 41188; observations: 2584183.
- Matured sampled outcomes across 1/6/24/48h: 122021; gap abstentions: 37991. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49601931433 · **Generation:** 4273 · **Legacy run:** 49601931433
**Main quote time:** 2026-12-15T17:29:59.288244+00:00 · **Legacy report time:** 2026-12-15T17:30:22.074665+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.0989 | 117.10 | +1.13% | 3.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.619 | 90.35 | +1.12% | 1.73x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | STRK/USD | 0.04394 | 66.26 | +2.32% | 0.42x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 4 | VVV/USD | 22.273 | 59.61 | -0.10% | 0.24x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.07245 | 57.36 | -0.80% | 0.81x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | LINK/USD | 6.94464 | 56.59 | -0.01% | 0.71x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ADA/USD | 0.12038 | 55.67 | -0.17% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | QNT/USD | 113.38 | 55.53 | -0.53% | 0.95x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | HYPE/USD | 61.51 | 55.30 | -0.19% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TIA/USD | 0.2293 | 54.28 | +0.13% | 4.66x | STRONG 72/100 | HIGH 67/100 | Watch |
| 11 | CRV/USD | 0.12005 | 45.88 | +0.58% | 0.24x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 12 | UNI/USD | 3.8211 | 44.60 | +0.15% | 0.84x | WEAK 42/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.619 | 80.10 | +1.28% | 1.60x | 7519 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 2 | BASED/USD | 0.04722 | 73.70 | +5.02% | 4.33x | 1087 | STRONG 82/100 | EXTREME 89/100 | Do nothing |
| 3 | LIGHTER/USD | 2.115 | 66.28 | +0.48% | 1.23x | 1820 | MODERATE 58/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
