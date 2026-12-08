# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T18:39:07.449805+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48131840722
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7f1e5a681500cfc5cf6d5238871258fd6fa45d10 (atomic ledger/results publication)
**Ledger generation:** 3439 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.86 | 98.963 | 95.893 | +8.24% | -0.31% | 1.46x | 8.2 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | AAVE/USD | 92.25 | 93.776 | 81.434 | +8.68% | +0.67% | 1.90x | 6.5 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 59.64 | 88.082 | 76.695 | +3.22% | -0.39% | 2.33x | 1.7 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.0037 | 84.359 | 73.029 | +2.60% | -0.73% | 6.57x | 0.3 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 755.31 | 79.321 | 66.201 | +2.12% | -0.38% | 3.19x | 7.3 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80045 | 75.371 | 66.957 | +1.73% | -0.13% | 1.91x | 0.4 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004152 | 74.228 | 67.165 | +10.05% | -0.65% | 2.03x | 19.3 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | SOL/USD | 60.96 | 70.905 | 75.389 | +3.15% | +0.12% | 0.49x | 3.3 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5954 | 69.939 | 59.696 | +1.14% | -0.40% | 2.23x | 3.4 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.757e-06 | 69.757 | 76.773 | +4.65% | -0.35% | 0.47x | 5.3 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07275 | 64.017 | 65.618 | +6.52% | -0.32% | 1.00x | 20.6 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | WEAK 27/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | LTC/USD | 35.48 | 63.769 | 62.583 | +1.28% | -0.06% | 1.15x | 2.8 | 2026-12-08T18:38:59.225434+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.893 | 341.86 | -0.31% | 1.46x |
| 2 | AAVE/USD | 81.434 | 92.25 | +0.67% | 1.90x |
| 3 | PEPE/USD | 76.773 | 3.757e-06 | -0.35% | 0.47x |
| 4 | HYPE/USD | 76.695 | 59.64 | -0.39% | 2.33x |
| 5 | SOL/USD | 75.389 | 60.96 | +0.12% | 0.49x |
| 6 | NEAR/USD | 73.029 | 3.0037 | -0.73% | 6.57x |
| 7 | BILL/USD | 67.165 | 0.004152 | -0.65% | 2.03x |
| 8 | XRP/USD | 66.957 | 0.80045 | -0.13% | 1.91x |
| 9 | ZEC/USD | 66.201 | 755.31 | -0.38% | 3.19x |
| 10 | SYRUP/USD | 65.618 | 0.07275 | -0.32% | 1.00x |
| 11 | LTC/USD | 62.583 | 35.48 | -0.06% | 1.15x |
| 12 | SUI/USD | 59.696 | 0.5954 | -0.40% | 2.23x |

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

- Persisted scans: 3439; predictions: 32188; observations: 2085505.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34626. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48131840722 · **Generation:** 3439 · **Legacy run:** 48131840722
**Main quote time:** 2026-12-08T18:39:07.449805+00:00 · **Legacy report time:** 2026-12-08T18:39:43.334902+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 341.86 | 98.96 | -0.31% | 1.46x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | AAVE/USD ⭐ | 92.25 | 93.78 | +0.67% | 1.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 59.64 | 88.08 | -0.39% | 2.33x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 3.0037 | 84.36 | -0.73% | 6.57x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 755.31 | 79.32 | -0.38% | 3.19x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.80045 | 75.37 | -0.13% | 1.91x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | BILL/USD | 0.004152 | 74.23 | -0.65% | 2.03x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 8 | SOL/USD | 60.96 | 70.91 | +0.12% | 0.49x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5954 | 69.94 | -0.40% | 2.23x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | PEPE/USD | 3.757e-06 | 69.76 | -0.35% | 0.47x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | SYRUP/USD | 0.07275 | 64.02 | -0.32% | 1.00x | WEAK 27/100 | EXTREME 92/100 | Do nothing |
| 12 | LTC/USD | 35.48 | 63.77 | -0.06% | 1.15x | WEAK 42/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 92.21 | 81.42 | +0.67% | 1.90x | 4864 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | KAS/USD | 0.02747 | 78.82 | +0.44% | 3.72x | 4285 | STRONG 89/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
