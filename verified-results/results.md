# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T18:28:48.852561+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49614478776
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 56ac64695c1fce5dd8bf8b83dc992dd4b7fcbd5d (atomic ledger/results publication)
**Ledger generation:** 4279 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.08 | 109.198 | 89.747 | +5.19% | +1.27% | 2.31x | 3.1 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09806 | 97.397 | 95.409 | +7.76% | +0.20% | 1.10x | 9.2 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CRV/USD | 0.123 | 92.700 | 72.951 | +5.50% | +0.95% | 9.19x | 0.8 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.04531 | 85.208 | 79.558 | +7.04% | +0.43% | 1.35x | 22.1 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ADA/USD | 0.121541 | 79.662 | 67.278 | +3.26% | -0.52% | 6.07x | 5.0 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1405.95 | 79.099 | 66.293 | +1.62% | -0.44% | 3.63x | 0.1 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 40.05 | 75.047 | 61.527 | +1.11% | -0.05% | 2.38x | 2.5 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75271 | 74.297 | 61.817 | +0.98% | -0.50% | 3.24x | 0.1 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BNB/USD | 436.41 | 70.427 | 56.102 | +0.37% | -0.13% | 4.67x | 3.0 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.6196 | 68.963 | 73.787 | +11.37% | -0.23% | 0.63x | 15.4 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | FARTCOIN/USD | 0.05773 | 68.273 | 66.196 | +5.91% | +0.42% | 1.00x | 26.0 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | LINK/USD | 7.07069 | 64.305 | 70.537 | +2.62% | -0.19% | 0.47x | 5.7 | 2026-12-15T18:28:42.717017+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.409 | 0.09806 | +0.20% | 1.10x |
| 2 | HYPE/USD | 89.747 | 64.08 | +1.27% | 2.31x |
| 3 | STRK/USD | 79.558 | 0.04531 | +0.43% | 1.35x |
| 4 | PEARL/USD | 73.787 | 1.6196 | -0.23% | 0.63x |
| 5 | CRV/USD | 72.951 | 0.123 | +0.95% | 9.19x |
| 6 | LINK/USD | 70.537 | 7.07069 | -0.19% | 0.47x |
| 7 | ADA/USD | 67.278 | 0.121541 | -0.52% | 6.07x |
| 8 | ETH/USD | 66.293 | 1405.95 | -0.44% | 3.63x |
| 9 | FARTCOIN/USD | 66.196 | 0.05773 | +0.42% | 1.00x |
| 10 | XRP/USD | 61.817 | 0.75271 | -0.50% | 3.24x |
| 11 | LTC/USD | 61.527 | 40.05 | -0.05% | 2.38x |
| 12 | BNB/USD | 56.102 | 436.41 | -0.13% | 4.67x |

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

- Persisted scans: 4279; predictions: 41260; observations: 2587747.
- Matured sampled outcomes across 1/6/24/48h: 122165; gap abstentions: 38111. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49614478776 · **Generation:** 4279 · **Legacy run:** 49614478776
**Main quote time:** 2026-12-15T18:28:48.852561+00:00 · **Legacy report time:** 2026-12-15T18:29:20.645803+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.08 | 109.20 | +1.27% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09806 | 97.40 | +0.20% | 1.10x | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | CRV/USD ⭐ | 0.123 | 92.70 | +0.95% | 9.19x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.04531 | 85.21 | +0.43% | 1.35x | STRONG 88/100 | HIGH 67/100 | Watch |
| 5 | ADA/USD | 0.121541 | 79.66 | -0.52% | 6.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1405.95 | 79.10 | -0.44% | 3.63x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 40.05 | 75.05 | -0.05% | 2.38x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.75271 | 74.30 | -0.50% | 3.24x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | BNB/USD | 436.41 | 70.43 | -0.13% | 4.67x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | PEARL/USD | 1.6196 | 68.96 | -0.23% | 0.63x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 11 | FARTCOIN/USD | 0.05773 | 68.27 | +0.42% | 1.00x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 12 | LINK/USD | 7.07069 | 64.30 | -0.19% | 0.47x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.91 | 99.67 | +1.27% | 2.31x | 17168 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CRV/USD ⭐ | 0.123 | 97.17 | +0.95% | 9.19x | 4517 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09798 | 86.00 | +0.20% | 1.10x | 12540 | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD ⭐ | 0.0455 | 82.01 | +0.43% | 1.35x | 10416 | STRONG 86/100 | HIGH 67/100 | Watch |
| 5 | ZBCN/USD | 0.001415 | 77.03 | +1.21% | 1.58x | 4271 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** HYPE/USD, ALGO/USD, CRV/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
