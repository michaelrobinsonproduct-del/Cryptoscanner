# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T23:07:00.367354+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50691807561
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ab7bfae19af5428b74739c13367a4d0a2dd1c2b (atomic ledger/results publication)
**Ledger generation:** 4826 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.726 | 104.898 | 94.632 | +7.53% | -0.95% | 3.27x | 10.7 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04098 | 75.976 | 77.162 | +5.05% | +0.34% | 0.71x | 2.4 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6655 | 69.914 | 76.306 | +10.84% | +0.21% | 0.26x | 3.0 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | APR/USD | 0.02267 | 66.095 | 71.873 | +7.29% | +0.27% | 0.29x | 8.7 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.8004 | 63.276 | 68.528 | +5.70% | -0.25% | 0.60x | 10.8 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | XMR/USD | 382.89 | 60.459 | 52.759 | +0.67% | +0.04% | 1.75x | 13.9 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10658 | 58.578 | 64.379 | +2.01% | +0.05% | 0.40x | 9.4 | 2026-12-20T23:06:56.101756+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.632 | 30.726 | -0.95% | 3.27x |
| 2 | NIGHT/USD | 77.162 | 0.04098 | +0.34% | 0.71x |
| 3 | PROS/USD | 76.306 | 0.6655 | +0.21% | 0.26x |
| 4 | APR/USD | 71.873 | 0.02267 | +0.27% | 0.29x |
| 5 | PIEVERSE/USD | 68.528 | 3.8004 | -0.25% | 0.60x |
| 6 | ALGO/USD | 64.379 | 0.10658 | +0.05% | 0.40x |
| 7 | XMR/USD | 52.759 | 382.89 | +0.04% | 1.75x |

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

- Persisted scans: 4826; predictions: 47481; observations: 2916027.
- Matured sampled outcomes across 1/6/24/48h: 140360; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50691807561 · **Generation:** 4826 · **Legacy run:** 50691807561
**Main quote time:** 2026-12-20T23:07:00.367354+00:00 · **Legacy report time:** 2026-12-20T23:07:34.936220+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.726 | 104.90 | -0.95% | 3.27x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | NIGHT/USD | 0.04098 | 75.98 | +0.34% | 0.71x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | PROS/USD | 0.6655 | 69.91 | +0.21% | 0.26x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 4 | APR/USD | 0.02267 | 66.10 | +0.27% | 0.29x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 5 | PIEVERSE/USD | 3.8004 | 63.28 | -0.25% | 0.60x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 6 | XMR/USD | 382.89 | 60.46 | +0.04% | 1.75x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | ALGO/USD | 0.10658 | 58.58 | +0.05% | 0.40x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.65 | 50.49 | +0.57% | 1.72x | 8573 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
