# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T00:29:24.750457+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47235996863
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0f930a6358f0eae6929478461b8ce0ec2b8febd8 (atomic ledger/results publication)
**Ledger generation:** 2928 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6583 | 75.609 | 58.617 | +1.28% | +0.40% | 2.58x | 10.6 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 40.45 | 74.716 | 60.226 | +0.92% | +0.25% | 2.32x | 2.5 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.8626 | 73.828 | 65.628 | +1.53% | +0.75% | 1.44x | 0.1 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 8.6944 | 73.277 | 61.235 | +1.27% | +0.48% | 1.96x | 5.3 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1623.57 | 69.238 | 57.027 | +0.74% | +0.49% | 1.98x | 6.3 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 362.54 | 67.415 | 64.752 | +1.45% | +0.51% | 1.01x | 0.8 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ADA/USD | 0.142175 | 65.601 | 58.624 | +1.11% | +0.59% | 1.40x | 8.2 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.358e-06 | 64.943 | 61.099 | +1.30% | +0.42% | 1.17x | 6.0 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 53372.3 | 62.916 | 62.749 | +1.16% | +0.33% | 0.85x | 0.7 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0571526 | 62.658 | 64.169 | +1.44% | +0.64% | 0.53x | 1.9 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 69.4 | 62.633 | 60.176 | +1.05% | +0.46% | 1.01x | 4.3 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BNB/USD | 524.28 | 60.959 | 58.592 | +1.13% | +0.48% | 1.00x | 8.6 | 2026-12-04T00:29:15.593242+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 65.628 | 0.8626 | +0.75% | 1.44x |
| 2 | XMR/USD | 64.752 | 362.54 | +0.51% | 1.01x |
| 3 | XDG/USD | 64.169 | 0.0571526 | +0.64% | 0.53x |
| 4 | XBT/USD | 62.749 | 53372.3 | +0.33% | 0.85x |
| 5 | LINK/USD | 61.235 | 8.6944 | +0.48% | 1.96x |
| 6 | PEPE/USD | 61.099 | 3.358e-06 | +0.42% | 1.17x |
| 7 | LTC/USD | 60.226 | 40.45 | +0.25% | 2.32x |
| 8 | SOL/USD | 60.176 | 69.4 | +0.46% | 1.01x |
| 9 | ADA/USD | 58.624 | 0.142175 | +0.59% | 1.40x |
| 10 | SUI/USD | 58.617 | 0.6583 | +0.40% | 2.58x |
| 11 | BNB/USD | 58.592 | 524.28 | +0.48% | 1.00x |
| 12 | ETH/USD | 57.027 | 1623.57 | +0.49% | 1.98x |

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

- Persisted scans: 2928; predictions: 26813; observations: 1776113.
- Matured sampled outcomes across 1/6/24/48h: 73855; gap abstentions: 28782. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47235996863 · **Generation:** 2928 · **Legacy run:** 47235996863
**Main quote time:** 2026-12-04T00:29:24.750457+00:00 · **Legacy report time:** 2026-12-04T00:30:22.171563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6583 | 75.61 | +0.40% | 2.58x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD | 40.45 | 74.72 | +0.25% | 2.32x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD | 0.8626 | 73.83 | +0.75% | 1.44x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 8.6944 | 73.28 | +0.48% | 1.96x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1623.57 | 69.24 | +0.49% | 1.98x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD | 362.54 | 67.42 | +0.51% | 1.01x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | ADA/USD | 0.142175 | 65.60 | +0.59% | 1.40x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD ⭐ | 3.358e-06 | 64.94 | +0.42% | 1.17x | STRONG 77/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD ⭐ | 53372.3 | 62.92 | +0.33% | 0.85x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0571526 | 62.66 | +0.64% | 0.53x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD ⭐ | 69.4 | 62.63 | +0.46% | 1.01x | STRONG 76/100 | HIGH 62/100 | Watch |
| 12 | BNB/USD ⭐ | 524.28 | 60.96 | +0.48% | 1.00x | STRONG 70/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CLOUD/USD | 0.064 | 86.59 | +3.23% | 24.88x | 5429 | STRONG 93/100 | VERY_HIGH 83/100 | Watch |
| 2 | UNI/USD | 4.5746 | 67.49 | +1.48% | 1.98x | 20566 | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | AVAX/USD | 6.284 | 67.46 | +1.14% | 4.67x | 15591 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 53187.8 | 66.48 | +1.39% | 1.16x | 453919 | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0570137 | 65.00 | +1.01% | 2.49x | 21217 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 523.45 | 64.85 | +1.12% | 2.10x | 11640 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD ⭐ | 0.6562 | 63.71 | +1.01% | 2.59x | 26545 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 69.2 | 62.71 | +0.92% | 1.44x | 98551 | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | PEPE/USD ⭐ | 3.358e-06 | 61.52 | +1.48% | 1.37x | 11503 | STRONG 86/100 | HIGH 55/100 | Watch |
| 10 | ETH/USD ⭐ | 1619.2 | 59.33 | +1.00% | 1.96x | 107488 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SUI/USD, ETH/USD, PEPE/USD, XBT/USD, XDG/USD, SOL/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
