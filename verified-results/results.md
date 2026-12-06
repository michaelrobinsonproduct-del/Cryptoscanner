# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T06:56:21.668832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47620228100
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c25c79092ba26ceb69235ab43ec524579d8c47a3 (atomic ledger/results publication)
**Ledger generation:** 3210 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.144e-06 | 91.632 | 80.217 | +4.59% | +1.55% | 1.37x | 6.4 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 260.11 | 85.402 | 83.446 | +5.08% | +0.23% | 1.08x | 14.3 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DRV/USD | 0.34574 | 84.447 | 70.903 | +4.90% | -0.29% | 3.40x | 0.3 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1389.32 | 79.745 | 87.347 | +4.63% | +0.16% | 0.16x | 0.1 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 147.0533 | 76.482 | 66.291 | +2.03% | +0.43% | 1.80x | 5.8 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 58.5 | 72.030 | 78.283 | +3.45% | +0.12% | 0.31x | 1.7 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | APE/USD | 0.03715 | 70.869 | 66.273 | +10.20% | +0.92% | 1.00x | 18.8 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | BCH/USD | 165.05 | 68.754 | 74.138 | +4.55% | +0.64% | 0.14x | 5.5 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0456497 | 68.071 | 73.146 | +2.60% | +0.27% | 0.36x | 0.2 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 32.77 | 66.251 | 64.982 | +1.64% | +0.55% | 0.85x | 3.1 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5643 | 62.170 | 57.346 | +0.59% | +0.41% | 1.28x | 3.5 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BNB/USD | 435.57 | 59.459 | 67.752 | +2.55% | -0.21% | 0.28x | 1.6 | 2026-12-06T06:56:14.954496+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 87.347 | 1389.32 | +0.16% | 0.16x |
| 2 | XMR/USD | 83.446 | 260.11 | +0.23% | 1.08x |
| 3 | PEPE/USD | 80.217 | 3.144e-06 | +1.55% | 1.37x |
| 4 | SOL/USD | 78.283 | 58.5 | +0.12% | 0.31x |
| 5 | BCH/USD | 74.138 | 165.05 | +0.64% | 0.14x |
| 6 | XDG/USD | 73.146 | 0.0456497 | +0.27% | 0.36x |
| 7 | DRV/USD | 70.903 | 0.34574 | -0.29% | 3.40x |
| 8 | BNB/USD | 67.752 | 435.57 | -0.21% | 0.28x |
| 9 | TAO/USD | 66.291 | 147.0533 | +0.43% | 1.80x |
| 10 | APE/USD | 66.273 | 0.03715 | +0.92% | 1.00x |
| 11 | LTC/USD | 64.982 | 32.77 | +0.55% | 0.85x |
| 12 | SUI/USD | 57.346 | 0.5643 | +0.41% | 1.28x |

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

- Persisted scans: 3210; predictions: 29481; observations: 1946816.
- Matured sampled outcomes across 1/6/24/48h: 82592; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 494 (sampled only; not a success-rate estimate).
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

**Writer:** 47620228100 · **Generation:** 3210 · **Legacy run:** 47620228100
**Main quote time:** 2026-12-06T06:56:21.668832+00:00 · **Legacy report time:** 2026-12-06T06:56:50.293650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.144e-06 | 91.63 | +1.55% | 1.37x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 260.11 | 85.40 | +0.23% | 1.08x | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | DRV/USD | 0.34574 | 84.45 | -0.29% | 3.40x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1389.32 | 79.74 | +0.16% | 0.16x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 147.0533 | 76.48 | +0.43% | 1.80x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 58.5 | 72.03 | +0.12% | 0.31x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | APE/USD | 0.03715 | 70.87 | +0.92% | 1.00x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 8 | BCH/USD | 165.05 | 68.75 | +0.64% | 0.14x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0456497 | 68.07 | +0.27% | 0.36x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 32.77 | 66.25 | +0.55% | 0.85x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | SUI/USD | 0.5643 | 62.17 | +0.41% | 1.28x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 12 | BNB/USD | 435.57 | 59.46 | -0.21% | 0.28x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.148e-06 | 91.18 | +1.55% | 1.37x | 10201 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 260.11 | 86.01 | +0.23% | 1.08x | 14306 | STRONG 83/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PEPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
