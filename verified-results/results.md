# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T22:35:29.462935+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49034587768
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b9e951c39b232839c0b21a8184943afc92eeb907 (atomic ledger/results publication)
**Ledger generation:** 3944 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 125.01 | 84.552 | 87.826 | +9.78% | +0.58% | 0.38x | 5.6 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 48073.5 | 74.442 | 72.005 | +2.43% | +0.06% | 1.21x | 0.0 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LTC/USD | 39.8 | 73.041 | 74.385 | +2.95% | +0.00% | 0.87x | 2.5 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.82878 | 71.107 | 71.802 | +7.91% | +0.17% | 0.84x | 35.1 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XMR/USD | 340.54 | 68.721 | 56.123 | +0.72% | +0.86% | 1.83x | 6.5 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TNSR/USD | 0.01586 | 62.620 | 66.456 | +7.23% | -0.13% | 0.68x | 19.0 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | AVAX/USD | 5.748 | 62.025 | 46.503 | +1.20% | +0.10% | 4.22x | 3.5 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1469.35 | 61.828 | 64.895 | +1.42% | +0.08% | 0.65x | 0.1 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.7833 | 60.643 | 63.265 | +1.19% | +0.07% | 0.70x | 0.1 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 57.65 | 58.405 | 58.531 | +0.63% | +0.07% | 0.95x | 1.7 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.272927 | 58.296 | 48.147 | +1.97% | +0.01% | 2.01x | 2.2 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 1.978 | 57.654 | 66.222 | +5.32% | -0.05% | 0.17x | 5.1 | 2026-12-12T22:35:23.462777+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 87.826 | 125.01 | +0.58% | 0.38x |
| 2 | LTC/USD | 74.385 | 39.8 | +0.00% | 0.87x |
| 3 | XBT/USD | 72.005 | 48073.5 | +0.06% | 1.21x |
| 4 | DGAI/USD | 71.802 | 0.82878 | +0.17% | 0.84x |
| 5 | TNSR/USD | 66.456 | 0.01586 | -0.13% | 0.68x |
| 6 | LIGHTER/USD | 66.222 | 1.978 | -0.05% | 0.17x |
| 7 | ETH/USD | 64.895 | 1469.35 | +0.08% | 0.65x |
| 8 | XRP/USD | 63.265 | 0.7833 | +0.07% | 0.70x |
| 9 | SOL/USD | 58.531 | 57.65 | +0.07% | 0.95x |
| 10 | XMR/USD | 56.123 | 340.54 | +0.86% | 1.83x |
| 11 | TRX/USD | 48.147 | 0.272927 | +0.01% | 2.01x |
| 12 | AVAX/USD | 46.503 | 5.748 | +0.10% | 4.22x |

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

- Persisted scans: 3944; predictions: 37565; observations: 2386644.
- Matured sampled outcomes across 1/6/24/48h: 109405; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 878 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49034587768 · **Generation:** 3944 · **Legacy run:** 49034587768
**Main quote time:** 2026-12-12T22:35:29.462935+00:00 · **Legacy report time:** 2026-12-12T22:36:16.539143+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 125.01 | 84.55 | +0.58% | 0.38x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD ⭐ | 48073.5 | 74.44 | +0.06% | 1.21x | STRONG 72/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD | 39.8 | 73.04 | +0.00% | 0.87x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD | 0.82878 | 71.11 | +0.17% | 0.84x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 5 | XMR/USD | 340.54 | 68.72 | +0.86% | 1.83x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | TNSR/USD | 0.01586 | 62.62 | -0.13% | 0.68x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 7 | AVAX/USD | 5.748 | 62.03 | +0.10% | 4.22x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1469.35 | 61.83 | +0.08% | 0.65x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.7833 | 60.64 | +0.07% | 0.70x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 57.65 | 58.40 | +0.07% | 0.95x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.272927 | 58.30 | +0.01% | 2.01x | STRONG 74/100 | HIGH 60/100 | Watch |
| 12 | LIGHTER/USD | 1.978 | 57.65 | -0.05% | 0.17x | WEAK 34/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48072 | 82.12 | +0.06% | 1.21x | 117060 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
