# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T18:28:45.160130+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48129832677
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f0c2fcf9f12229123e07421837b4f5258bf51cfc (atomic ledger/results publication)
**Ledger generation:** 3438 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.28 | 89.514 | 85.355 | +8.05% | -0.66% | 1.75x | 29.3 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | SOL/USD | 60.87 | 87.924 | 74.321 | +2.99% | -0.28% | 10.19x | 3.3 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 757.02 | 86.160 | 67.956 | +2.35% | +0.64% | 4.55x | 7.0 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | AAVE/USD | 92.02 | 84.225 | 81.236 | +8.41% | +0.49% | 1.05x | 6.5 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.0018 | 83.314 | 70.575 | +2.53% | -0.45% | 9.82x | 4.3 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 59.39 | 80.969 | 73.663 | +2.79% | -0.02% | 1.74x | 1.7 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004197 | 71.946 | 70.777 | +11.24% | +0.31% | 0.96x | 12.0 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.746e-06 | 69.217 | 74.684 | +4.35% | +0.11% | 0.40x | 5.3 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.7984 | 66.462 | 64.819 | +1.47% | -0.34% | 1.34x | 1.0 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07297 | 65.449 | 69.773 | +6.84% | +0.62% | 0.26x | 12.3 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | LTC/USD | 35.52 | 65.159 | 61.975 | +1.40% | -0.17% | 1.40x | 5.6 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5951 | 59.771 | 60.017 | +1.09% | -0.25% | 1.10x | 3.4 | 2026-12-08T18:28:38.435314+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 85.355 | 341.28 | -0.66% | 1.75x |
| 2 | AAVE/USD | 81.236 | 92.02 | +0.49% | 1.05x |
| 3 | PEPE/USD | 74.684 | 3.746e-06 | +0.11% | 0.40x |
| 4 | SOL/USD | 74.321 | 60.87 | -0.28% | 10.19x |
| 5 | HYPE/USD | 73.663 | 59.39 | -0.02% | 1.74x |
| 6 | BILL/USD | 70.777 | 0.004197 | +0.31% | 0.96x |
| 7 | NEAR/USD | 70.575 | 3.0018 | -0.45% | 9.82x |
| 8 | SYRUP/USD | 69.773 | 0.07297 | +0.62% | 0.26x |
| 9 | ZEC/USD | 67.956 | 757.02 | +0.64% | 4.55x |
| 10 | XRP/USD | 64.819 | 0.7984 | -0.34% | 1.34x |
| 11 | LTC/USD | 61.975 | 35.52 | -0.17% | 1.40x |
| 12 | SUI/USD | 60.017 | 0.5951 | -0.25% | 1.10x |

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

- Persisted scans: 3438; predictions: 32176; observations: 2084916.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34590. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48129832677 · **Generation:** 3438 · **Legacy run:** 48129832677
**Main quote time:** 2026-12-08T18:28:45.160130+00:00 · **Legacy report time:** 2026-12-08T18:29:14.508971+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 341.28 | 89.51 | -0.66% | 1.75x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 2 | SOL/USD | 60.87 | 87.92 | -0.28% | 10.19x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD ⭐ | 757.02 | 86.16 | +0.64% | 4.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD ⭐ | 92.02 | 84.23 | +0.49% | 1.05x | STRONG 87/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 3.0018 | 83.31 | -0.45% | 9.82x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 59.39 | 80.97 | -0.02% | 1.74x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | BILL/USD | 0.004197 | 71.95 | +0.31% | 0.96x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 8 | PEPE/USD | 3.746e-06 | 69.22 | +0.11% | 0.40x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.7984 | 66.46 | -0.34% | 1.34x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | SYRUP/USD | 0.07297 | 65.45 | +0.62% | 0.26x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 11 | LTC/USD | 35.52 | 65.16 | -0.17% | 1.40x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.5951 | 59.77 | -0.25% | 1.10x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 91.7 | 81.47 | +0.49% | 1.05x | 4796 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 756.94 | 78.12 | +0.64% | 4.55x | 23748 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
