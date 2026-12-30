# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T09:59:21.732064+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52725486403
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0f085349e7648910955aa32d8118f2a0954fa1bd (atomic ledger/results publication)
**Ledger generation:** 5926 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12047 | 102.978 | 93.748 | +6.01% | +0.30% | 1.77x | 6.6 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09728 | 98.037 | 99.318 | +8.60% | -0.12% | 0.93x | 1.0 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZEC/USD | 932.39 | 97.509 | 97.478 | +7.81% | -0.74% | 1.37x | 5.0 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04505 | 96.000 | 97.779 | +10.39% | -0.18% | 0.91x | 4.4 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003583 | 87.895 | 94.221 | +9.34% | -0.83% | 0.78x | 5.6 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3736 | 84.794 | 81.577 | +4.13% | +0.05% | 1.29x | 4.6 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | STRK/USD | 0.06419 | 82.478 | 91.166 | +9.39% | -1.39% | 0.82x | 9.4 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.75501 | 75.119 | 59.967 | +0.72% | +0.03% | 2.55x | 0.1 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DASH/USD | 31.927 | 71.949 | 84.263 | +9.33% | -1.31% | 0.42x | 10.7 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1572.88 | 71.331 | 71.687 | +2.39% | +0.06% | 0.93x | 0.1 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1244 | 67.088 | 74.449 | +6.51% | +0.48% | 0.02x | 16.1 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 60.19 | 65.853 | 64.675 | +1.50% | -0.23% | 1.23x | 1.7 | 2026-12-30T09:59:14.160877+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.318 | 0.09728 | -0.12% | 0.93x |
| 2 | NIGHT/USD | 97.779 | 0.04505 | -0.18% | 0.91x |
| 3 | ZEC/USD | 97.478 | 932.39 | -0.74% | 1.37x |
| 4 | PENGU/USD | 94.221 | 0.003583 | -0.83% | 0.78x |
| 5 | ALGO/USD | 93.748 | 0.12047 | +0.30% | 1.77x |
| 6 | STRK/USD | 91.166 | 0.06419 | -1.39% | 0.82x |
| 7 | DASH/USD | 84.263 | 31.927 | -1.31% | 0.42x |
| 8 | NEAR/USD | 81.577 | 2.3736 | +0.05% | 1.29x |
| 9 | ENA/USD | 74.449 | 0.1244 | +0.48% | 0.02x |
| 10 | ETH/USD | 71.687 | 1572.88 | +0.06% | 0.93x |
| 11 | SOL/USD | 64.675 | 60.19 | -0.23% | 1.23x |
| 12 | XRP/USD | 59.967 | 0.75501 | +0.03% | 2.55x |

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

- Persisted scans: 5926; predictions: 57142; observations: 3578783.
- Matured sampled outcomes across 1/6/24/48h: 174173; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52725486403 · **Generation:** 5926 · **Legacy run:** 52725486403
**Main quote time:** 2026-12-30T09:59:21.732064+00:00 · **Legacy report time:** 2026-12-30T10:00:00.833375+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.12047 | 102.98 | +0.30% | 1.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.09728 | 98.04 | -0.12% | 0.93x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD | 932.39 | 97.51 | -0.74% | 1.37x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.04505 | 96.00 | -0.18% | 0.91x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD | 0.003583 | 87.89 | -0.83% | 0.78x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.3736 | 84.79 | +0.05% | 1.29x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | STRK/USD | 0.06419 | 82.48 | -1.39% | 0.82x | MODERATE 46/100 | VERY_HIGH 72/100 | Do nothing |
| 8 | XRP/USD | 0.75501 | 75.12 | +0.03% | 2.55x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | DASH/USD | 31.927 | 71.95 | -1.31% | 0.42x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 10 | ETH/USD | 1572.88 | 71.33 | +0.06% | 0.93x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | ENA/USD | 0.1244 | 67.09 | +0.48% | 0.02x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 60.19 | 65.85 | -0.23% | 1.23x | WEAK 43/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3714 | 94.59 | +0.05% | 1.29x | 19722 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.12047 | 88.99 | +0.30% | 1.77x | 13202 | STRONG 94/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
