# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T22:13:33.446667+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49658883491
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cb22525360572d28c828ef6985f796fe49364da (atomic ledger/results publication)
**Ledger generation:** 4301 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10066 | 97.787 | 96.019 | +10.62% | +0.70% | 0.83x | 8.0 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 23.403 | 95.023 | 90.595 | +8.75% | +0.09% | 1.40x | 7.7 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.8 | 85.013 | 75.008 | +3.09% | -0.51% | 2.25x | 3.2 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.6214 | 73.700 | 70.635 | +11.49% | -1.33% | 1.97x | 22.3 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | ADA/USD | 0.121101 | 73.565 | 64.664 | +2.89% | +0.04% | 1.87x | 3.7 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3409 | 73.048 | 66.891 | +1.97% | -0.36% | 1.80x | 3.8 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75249 | 71.262 | 61.611 | +0.95% | -0.26% | 2.10x | 0.1 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 144.9316 | 68.988 | 54.613 | +0.41% | -0.13% | 6.52x | 6.6 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | CRV/USD | 0.12258 | 65.640 | 67.231 | +5.14% | -0.01% | 0.84x | 10.6 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1398.93 | 64.393 | 62.741 | +1.11% | -0.14% | 1.24x | 0.1 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | CC/USD | 0.07308 | 62.978 | 69.258 | +4.47% | +0.15% | 0.30x | 4.1 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.02545 | 58.187 | 68.039 | +1.97% | -0.34% | 0.19x | 1.5 | 2026-12-15T22:13:27.392147+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.019 | 0.10066 | +0.70% | 0.83x |
| 2 | VVV/USD | 90.595 | 23.403 | +0.09% | 1.40x |
| 3 | HYPE/USD | 75.008 | 62.8 | -0.51% | 2.25x |
| 4 | PEARL/USD | 70.635 | 1.6214 | -1.33% | 1.97x |
| 5 | CC/USD | 69.258 | 0.07308 | +0.15% | 0.30x |
| 6 | LINK/USD | 68.039 | 7.02545 | -0.34% | 0.19x |
| 7 | CRV/USD | 67.231 | 0.12258 | -0.01% | 0.84x |
| 8 | NEAR/USD | 66.891 | 2.3409 | -0.36% | 1.80x |
| 9 | ADA/USD | 64.664 | 0.121101 | +0.04% | 1.87x |
| 10 | ETH/USD | 62.741 | 1398.93 | -0.14% | 1.24x |
| 11 | XRP/USD | 61.611 | 0.75249 | -0.26% | 2.10x |
| 12 | TAO/USD | 54.613 | 144.9316 | -0.13% | 6.52x |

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

- Persisted scans: 4301; predictions: 41524; observations: 2600823.
- Matured sampled outcomes across 1/6/24/48h: 122693; gap abstentions: 38491. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49658883491 · **Generation:** 4301 · **Legacy run:** 49658883491
**Main quote time:** 2026-12-15T22:13:33.446667+00:00 · **Legacy report time:** 2026-12-15T22:13:58.821814+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10066 | 97.79 | +0.70% | 0.83x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 23.403 | 95.02 | +0.09% | 1.40x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 62.8 | 85.01 | -0.51% | 2.25x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD | 1.6214 | 73.70 | -1.33% | 1.97x | MODERATE 47/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | ADA/USD | 0.121101 | 73.56 | +0.04% | 1.87x | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.3409 | 73.05 | -0.36% | 1.80x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.75249 | 71.26 | -0.26% | 2.10x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 144.9316 | 68.99 | -0.13% | 6.52x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | CRV/USD | 0.12258 | 65.64 | -0.01% | 0.84x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | ETH/USD | 1398.93 | 64.39 | -0.14% | 1.24x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | CC/USD | 0.07308 | 62.98 | +0.15% | 0.30x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.02545 | 58.19 | -0.34% | 0.19x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.403 | 94.26 | +0.09% | 1.40x | 9665 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
