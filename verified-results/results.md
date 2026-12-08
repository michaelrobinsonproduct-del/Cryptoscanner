# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T17:28:46.760384+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48117917206
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6f5a44a54b2fd3d10fc244090ea8cf5bf1420ec6 (atomic ledger/results publication)
**Ledger generation:** 3432 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 334.68 | 84.726 | 92.118 | +5.96% | -0.08% | 0.30x | 9.3 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ENA/USD | 0.0936 | 78.963 | 74.894 | +6.24% | +1.42% | 0.70x | 21.4 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | HYPE/USD | 58.18 | 75.456 | 58.127 | +0.69% | +0.47% | 4.35x | 3.4 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDC/USD | 0.02548 | 74.771 | 58.197 | +3.66% | +0.32% | 4.23x | 7.9 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | AAVE/USD | 89.99 | 73.404 | 77.243 | +6.02% | +0.48% | 0.38x | 7.8 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 59.28 | 73.066 | 56.289 | +0.30% | +0.36% | 9.40x | 1.7 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | BILL/USD | 0.004082 | 71.189 | 69.296 | +8.19% | +0.20% | 1.09x | 14.7 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ANTS/USD | 0.302 | 67.074 | 72.642 | +9.62% | +0.33% | 0.28x | 9.9 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.698e-06 | 62.922 | 66.216 | +3.01% | +0.14% | 0.60x | 2.7 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 35.3 | 59.396 | 58.978 | +0.77% | +0.40% | 0.84x | 2.8 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07178 | 57.862 | 58.853 | +5.10% | +0.84% | 0.48x | 15.3 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.78899 | 57.659 | 56.378 | +0.28% | +0.43% | 0.91x | 1.1 | 2026-12-08T17:28:38.343904+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 92.118 | 334.68 | -0.08% | 0.30x |
| 2 | AAVE/USD | 77.243 | 89.99 | +0.48% | 0.38x |
| 3 | ENA/USD | 74.894 | 0.0936 | +1.42% | 0.70x |
| 4 | ANTS/USD | 72.642 | 0.302 | +0.33% | 0.28x |
| 5 | BILL/USD | 69.296 | 0.004082 | +0.20% | 1.09x |
| 6 | PEPE/USD | 66.216 | 3.698e-06 | +0.14% | 0.60x |
| 7 | LTC/USD | 58.978 | 35.3 | +0.40% | 0.84x |
| 8 | SYRUP/USD | 58.853 | 0.07178 | +0.84% | 0.48x |
| 9 | XDC/USD | 58.197 | 0.02548 | +0.32% | 4.23x |
| 10 | HYPE/USD | 58.127 | 58.18 | +0.47% | 4.35x |
| 11 | XRP/USD | 56.378 | 0.78899 | +0.43% | 0.91x |
| 12 | SOL/USD | 56.289 | 59.28 | +0.36% | 9.40x |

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

- Persisted scans: 3432; predictions: 32104; observations: 2081383.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34446. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48117917206 · **Generation:** 3432 · **Legacy run:** 48117917206
**Main quote time:** 2026-12-08T17:28:46.760384+00:00 · **Legacy report time:** 2026-12-08T17:29:16.050533+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 334.68 | 84.73 | -0.08% | 0.30x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | ENA/USD | 0.0936 | 78.96 | +1.42% | 0.70x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD ⭐ | 58.18 | 75.46 | +0.47% | 4.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDC/USD ⭐ | 0.02548 | 74.77 | +0.32% | 4.23x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | AAVE/USD | 89.99 | 73.40 | +0.48% | 0.38x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 59.28 | 73.07 | +0.36% | 9.40x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | BILL/USD ⭐ | 0.004082 | 71.19 | +0.20% | 1.09x | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 8 | ANTS/USD | 0.302 | 67.07 | +0.33% | 0.28x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 9 | PEPE/USD | 3.698e-06 | 62.92 | +0.14% | 0.60x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 35.3 | 59.40 | +0.40% | 0.84x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | SYRUP/USD | 0.07178 | 57.86 | +0.84% | 0.48x | MODERATE 54/100 | EXTREME 88/100 | Do nothing |
| 12 | XRP/USD | 0.78899 | 57.66 | +0.43% | 0.91x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02548 | 78.78 | +0.32% | 4.23x | 4371 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.004067 | 70.27 | +0.20% | 1.09x | 2438 | MODERATE 60/100 | EXTREME 86/100 | Do nothing |
| 3 | HYPE/USD ⭐ | 58.24 | 64.08 | +0.47% | 4.35x | 14668 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | KAS/USD | 0.0272 | 61.29 | +0.30% | 1.75x | 4272 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** HYPE/USD, XDC/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
