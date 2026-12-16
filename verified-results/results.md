# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T23:59:42.959538+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49678329518
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d2798a9d2473cbacf96406263c19fa8fe0948f6c (atomic ledger/results publication)
**Ledger generation:** 4311 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09919 | 104.926 | 95.462 | +9.00% | -1.11% | 3.96x | 9.1 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | LTC/USD | 40.66 | 91.034 | 72.326 | +2.65% | +0.74% | 15.56x | 2.5 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZBCN/USD | 0.001394 | 85.347 | 66.747 | +7.23% | +0.72% | 18.97x | 21.5 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | VVV/USD | 22.973 | 83.379 | 91.725 | +6.75% | -0.35% | 0.34x | 3.9 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.05825 | 76.934 | 78.025 | +6.86% | -0.43% | 1.11x | 12.0 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3327 | 70.954 | 63.524 | +1.62% | -0.29% | 1.89x | 5.6 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LINK/USD | 6.92161 | 70.402 | 55.989 | +0.46% | -0.12% | 3.27x | 2.6 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.07274 | 69.100 | 64.860 | +3.99% | -0.34% | 1.60x | 5.5 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 62.02 | 65.366 | 66.834 | +1.81% | -0.03% | 0.87x | 1.6 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DRV/USD | 0.30832 | 62.336 | 68.901 | +8.14% | +0.24% | 0.22x | 16.2 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | XAUT/USD | 3678.5 | 56.469 | 41.673 | +0.86% | -0.04% | 3.82x | 0.3 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.6031 | 55.158 | 71.832 | +10.23% | -2.53% | 0.60x | 18.1 | 2026-12-15T23:59:36.066184+00:00 | Not calibrated | WEAK 28/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.462 | 0.09919 | -1.11% | 3.96x |
| 2 | VVV/USD | 91.725 | 22.973 | -0.35% | 0.34x |
| 3 | FARTCOIN/USD | 78.025 | 0.05825 | -0.43% | 1.11x |
| 4 | LTC/USD | 72.326 | 40.66 | +0.74% | 15.56x |
| 5 | PEARL/USD | 71.832 | 1.6031 | -2.53% | 0.60x |
| 6 | DRV/USD | 68.901 | 0.30832 | +0.24% | 0.22x |
| 7 | HYPE/USD | 66.834 | 62.02 | -0.03% | 0.87x |
| 8 | ZBCN/USD | 66.747 | 0.001394 | +0.72% | 18.97x |
| 9 | CC/USD | 64.860 | 0.07274 | -0.34% | 1.60x |
| 10 | NEAR/USD | 63.524 | 2.3327 | -0.29% | 1.89x |
| 11 | LINK/USD | 55.989 | 6.92161 | -0.12% | 3.27x |
| 12 | XAUT/USD | 41.673 | 3678.5 | -0.04% | 3.82x |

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

- Persisted scans: 4311; predictions: 41644; observations: 2606783.
- Matured sampled outcomes across 1/6/24/48h: 122957; gap abstentions: 38646. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49678329518 · **Generation:** 4311 · **Legacy run:** 49678329518
**Main quote time:** 2026-12-15T23:59:42.959538+00:00 · **Legacy report time:** 2026-12-16T00:00:14.027425+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09919 | 104.93 | -1.11% | 3.96x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | LTC/USD | 40.66 | 91.03 | +0.74% | 15.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZBCN/USD | 0.001394 | 85.35 | +0.72% | 18.97x | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 4 | VVV/USD | 22.973 | 83.38 | -0.35% | 0.34x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 5 | FARTCOIN/USD | 0.05825 | 76.93 | -0.43% | 1.11x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 6 | NEAR/USD | 2.3327 | 70.95 | -0.29% | 1.89x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | LINK/USD | 6.92161 | 70.40 | -0.12% | 3.27x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.07274 | 69.10 | -0.34% | 1.60x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 62.02 | 65.37 | -0.03% | 0.87x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | DRV/USD | 0.30832 | 62.34 | +0.24% | 0.22x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 11 | XAUT/USD | 3678.5 | 56.47 | -0.04% | 3.82x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | PEARL/USD | 1.6031 | 55.16 | -2.53% | 0.60x | WEAK 28/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
