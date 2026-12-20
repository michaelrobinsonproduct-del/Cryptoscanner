# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T14:52:39.967234+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50639212803
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 310e6edc424c1d46eaf4895aa0486351395bf6c3 (atomic ledger/results publication)
**Ledger generation:** 4791 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.619 | 91.285 | 94.309 | +10.65% | -0.26% | 0.83x | 11.4 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1631 | 81.481 | 71.317 | +6.05% | -0.97% | 3.10x | 6.2 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.8625 | 77.358 | 67.199 | +7.43% | +0.53% | 1.75x | 23.6 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04087 | 58.072 | 73.056 | +4.77% | -1.90% | 0.45x | 2.4 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | ARB/USD | 0.1137 | 47.476 | 50.907 | +3.08% | -0.96% | 1.14x | 17.6 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10666 | 45.192 | 53.986 | +2.09% | -0.04% | 0.14x | 7.5 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4906 | 45.119 | 41.945 | +1.92% | +0.62% | 1.01x | 15.4 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.08126 | 37.719 | 41.472 | +1.50% | +0.43% | 0.41x | 11.1 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.7203 | 22.854 | 28.299 | +0.27% | +0.04% | 0.44x | 10.7 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | BLESS/USD | 0.009502 | 13.118 | 20.671 | +1.45% | -0.97% | 0.73x | 41.2 | 2026-12-20T14:52:33.026625+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.309 | 31.619 | -0.26% | 0.83x |
| 2 | NIGHT/USD | 73.056 | 0.04087 | -1.90% | 0.45x |
| 3 | PONS/USD | 71.317 | 0.1631 | -0.97% | 3.10x |
| 4 | PIEVERSE/USD | 67.199 | 3.8625 | +0.53% | 1.75x |
| 5 | ALGO/USD | 53.986 | 0.10666 | -0.04% | 0.14x |
| 6 | ARB/USD | 50.907 | 0.1137 | -0.96% | 1.14x |
| 7 | PEARL/USD | 41.945 | 1.4906 | +0.62% | 1.01x |
| 8 | TRUST/USD | 41.472 | 0.08126 | +0.43% | 0.41x |
| 9 | MORPHO/USD | 28.299 | 1.7203 | +0.04% | 0.44x |
| 10 | BLESS/USD | 20.671 | 0.009502 | -0.97% | 0.73x |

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

- Persisted scans: 4791; predictions: 47128; observations: 2894919.
- Matured sampled outcomes across 1/6/24/48h: 139147; gap abstentions: 45788. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50639212803 · **Generation:** 4791 · **Legacy run:** 50639212803
**Main quote time:** 2026-12-20T14:52:39.967234+00:00 · **Legacy report time:** 2026-12-20T14:53:18.310253+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.619 | 91.28 | -0.26% | 0.83x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 2 | PONS/USD | 0.1631 | 81.48 | -0.97% | 3.10x | STRONG 71/100 | HIGH 66/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.8625 | 77.36 | +0.53% | 1.75x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 4 | NIGHT/USD | 0.04087 | 58.07 | -1.90% | 0.45x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | ARB/USD | 0.1137 | 47.48 | -0.96% | 1.14x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | ALGO/USD | 0.10666 | 45.19 | -0.04% | 0.14x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PEARL/USD ⭐ | 1.4906 | 45.12 | +0.62% | 1.01x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 8 | TRUST/USD | 0.08126 | 37.72 | +0.43% | 0.41x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 9 | MORPHO/USD | 1.7203 | 22.85 | +0.04% | 0.44x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | BLESS/USD | 0.009502 | 13.12 | -0.97% | 0.73x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8676 | 76.98 | +0.53% | 1.75x | 3358 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.4905 | 50.59 | +0.62% | 1.01x | 7588 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
